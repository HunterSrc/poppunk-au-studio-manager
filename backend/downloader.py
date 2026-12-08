"""Async download manager, GitHub release resolver, and SSE event bus."""

from __future__ import annotations

import asyncio
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, AsyncGenerator, Optional
from urllib.parse import unquote, urlparse

import httpx

from backend import database, portable_export, security
from backend.models import DownloadSourceType, DownloadStatus, PluginRecord, PluginTier


def _utc_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class EventBus:
    """In-memory pub/sub for Server-Sent Events (SSE)."""

    def __init__(self) -> None:
        self._subscribers: set[asyncio.Queue[dict[str, Any]]] = set()

    def subscribe(self) -> asyncio.Queue[dict[str, Any]]:
        q: asyncio.Queue[dict[str, Any]] = asyncio.Queue(maxsize=200)
        self._subscribers.add(q)
        return q

    def unsubscribe(self, q: asyncio.Queue[dict[str, Any]]) -> None:
        self._subscribers.discard(q)

    async def publish(self, event: dict[str, Any]) -> None:
        event.setdefault("timestamp", _utc_iso())
        dead: list[asyncio.Queue[dict[str, Any]]] = []
        for q in list(self._subscribers):
            try:
                q.put_nowait(event)
            except asyncio.QueueFull:
                try:
                    q.get_nowait()
                    q.put_nowait(event)
                except Exception:
                    dead.append(q)
        for q in dead:
            self._subscribers.discard(q)

    async def stream(self) -> AsyncGenerator[dict[str, Any], None]:
        q = self.subscribe()
        try:
            while True:
                try:
                    event = await asyncio.wait_for(q.get(), timeout=20.0)
                    yield event
                except asyncio.TimeoutError:
                    yield {"type": "heartbeat", "timestamp": _utc_iso()}
        finally:
            self.unsubscribe(q)


event_bus = EventBus()


async def resolve_github_release_asset(
    client: httpx.AsyncClient,
    repo: str,
    asset_pattern: Optional[str] = None,
) -> tuple[str, str, str]:
    """Resolve the newest non-prerelease macOS asset from a verified GitHub repo."""
    ok_org, reason = security.validate_github_repo(repo)
    if not ok_org:
        raise ValueError(reason)

    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "PopPunkAUStudio/1.0",
    }

    # Check repository stars (gracefully tolerate rate limits)
    repo_resp = await client.get(f"https://api.github.com/repos/{repo}", headers=headers)
    if repo_resp.status_code == 200:
        stars = int(repo_resp.json().get("stargazers_count", 0))
        ok_stars, star_reason = security.validate_github_repo(repo, stars=stars)
        if not ok_stars:
            raise ValueError(star_reason)
    elif repo_resp.status_code not in (403, 429):
        raise ValueError(f"GitHub repo lookup failed ({repo_resp.status_code}) for {repo}")

    rel_resp = await client.get(
        f"https://api.github.com/repos/{repo}/releases?per_page=10",
        headers=headers,
    )
    if rel_resp.status_code != 200:
        raise ValueError(f"GitHub releases lookup failed ({rel_resp.status_code}) for {repo}")

    pattern = re.compile(
        asset_pattern or r"(mac|osx|darwin).*\.(dmg|pkg|zip)$",
        re.IGNORECASE,
    )

    for rel in rel_resp.json():
        if rel.get("draft") or rel.get("prerelease"):
            continue
        tag = rel.get("tag_name") or ""
        for asset in rel.get("assets", []):
            name = asset.get("name", "")
            lower = name.lower()
            if any(bad in lower for bad in ("dsym", "win32", "win64", "linux", ".exe", ".deb", ".rpm")):
                continue
            if pattern.search(name):
                dl_url = asset.get("browser_download_url")
                if dl_url:
                    return dl_url, name, tag

    raise ValueError(f"No non-prerelease macOS asset found for GitHub repo {repo}")


def _extract_filename(url: str, headers: httpx.Headers, fallback_id: str) -> str:
    cd = headers.get("content-disposition", "")
    m = re.search(r'filename\*?=(?:UTF-8\'\')?["\']?([^"\';]+)', cd, re.IGNORECASE)
    if m:
        name = Path(unquote(m.group(1).strip())).name
        if name:
            return name

    path_name = Path(unquote(urlparse(url).path)).name
    if path_name and "." in path_name:
        return path_name
    return f"{fallback_id}.dmg"


class DownloadManager:
    """Coordinates concurrent verified downloads with SSE progress reporting."""

    def __init__(self) -> None:
        self._active_tasks: dict[str, asyncio.Task[None]] = {}
        self._semaphore: Optional[asyncio.Semaphore] = None
        self._semaphore_limit: int = 0

    def active_count(self) -> int:
        return sum(1 for t in self._active_tasks.values() if not t.done())

    def _get_semaphore(self, limit: int) -> asyncio.Semaphore:
        if self._semaphore is None or self._semaphore_limit != limit:
            self._semaphore = asyncio.Semaphore(max(1, limit))
            self._semaphore_limit = max(1, limit)
        return self._semaphore

    async def enqueue(self, plugin_id: str) -> PluginRecord:
        plugin = database.get_plugin(plugin_id)
        if plugin is None:
            raise KeyError(f"Plugin not found: {plugin_id}")
        if plugin.tier == PluginTier.ACCOUNT.value:
            raise ValueError("Plugin Tier B (account) richiede download manuale dal portale ufficiale.")

        existing = self._active_tasks.get(plugin_id)
        if existing and not existing.done():
            return plugin

        updated = database.update_plugin_fields(
            plugin_id,
            download_status=DownloadStatus.QUEUED.value,
            last_error=None,
        )
        await event_bus.publish(
            {
                "type": "download_queued",
                "plugin_id": plugin_id,
                "status": DownloadStatus.QUEUED.value,
                "progress": 0,
                "message": f"{plugin.name} in coda per il download",
            }
        )
        task = asyncio.create_task(self._run_download(plugin_id))
        self._active_tasks[plugin_id] = task
        return updated or plugin

    async def _run_download(self, plugin_id: str) -> None:
        settings = database.get_settings()
        sem = self._get_semaphore(settings.max_concurrent_downloads)
        async with sem:
            plugin = database.get_plugin(plugin_id)
            if plugin is None:
                return

            database.update_plugin_fields(
                plugin_id,
                download_status=DownloadStatus.DOWNLOADING.value,
                last_error=None,
            )
            await event_bus.publish(
                {
                    "type": "download_progress",
                    "plugin_id": plugin_id,
                    "status": DownloadStatus.DOWNLOADING.value,
                    "progress": 0,
                    "speed_mbps": 0.0,
                    "downloaded_mb": 0.0,
                    "total_mb": 0.0,
                    "message": f"Avvio download {plugin.name}...",
                }
            )

            temp_path: Optional[Path] = None
            try:
                async with httpx.AsyncClient(
                    follow_redirects=True,
                    timeout=httpx.Timeout(connect=20.0, read=120.0, write=30.0, pool=20.0),
                    headers={"User-Agent": "PopPunkAUStudio/1.0"},
                ) as client:
                    target_url = plugin.download_url
                    resolved_version = plugin.version
                    suggested_name: Optional[str] = None

                    if (
                        plugin.download_source_type == DownloadSourceType.GITHUB_RELEASE.value
                        and plugin.github_repo
                    ):
                        target_url, suggested_name, resolved_version = await resolve_github_release_asset(
                            client, plugin.github_repo, plugin.github_asset_pattern
                        )

                    ok_init, init_reason = security.is_url_allowed(target_url)
                    if not ok_init:
                        raise ValueError(f"Security block: {init_reason}")

                    dest_dir = portable_export.get_plugin_download_dir(
                        settings.download_dir, plugin
                    )
                    dest_dir.mkdir(parents=True, exist_ok=True)

                    async with client.stream("GET", target_url) as resp:
                        if resp.status_code >= 400:
                            raise ValueError(f"HTTP {resp.status_code} su {target_url}")

                        final_url = str(resp.url)
                        ok_chain, chain_reason = security.validate_redirect_chain(
                            target_url, final_url
                        )
                        if not ok_chain:
                            raise ValueError(f"Redirect security block: {chain_reason}")

                        filename = suggested_name or _extract_filename(
                            final_url, resp.headers, plugin.id
                        )
                        final_path = dest_dir / filename
                        temp_path = dest_dir / f"{filename}.part"

                        total_bytes = int(resp.headers.get("content-length") or 0)
                        downloaded = 0
                        start_t = time.monotonic()
                        last_emit_t = start_t

                        with temp_path.open("wb") as fh:
                            async for chunk in resp.aiter_bytes(chunk_size=65536):
                                if not chunk:
                                    continue
                                fh.write(chunk)
                                downloaded += len(chunk)
                                now_t = time.monotonic()
                                if now_t - last_emit_t >= 0.25:
                                    elapsed = max(now_t - start_t, 0.001)
                                    speed_mbps = round((downloaded * 8) / (elapsed * 1_000_000), 2)
                                    progress = (
                                        min(99, int((downloaded / total_bytes) * 100))
                                        if total_bytes > 0
                                        else 0
                                    )
                                    await event_bus.publish(
                                        {
                                            "type": "download_progress",
                                            "plugin_id": plugin_id,
                                            "status": DownloadStatus.DOWNLOADING.value,
                                            "progress": progress,
                                            "speed_mbps": speed_mbps,
                                            "downloaded_mb": round(downloaded / (1024 * 1024), 2),
                                            "total_mb": round(total_bytes / (1024 * 1024), 2)
                                            if total_bytes
                                            else 0.0,
                                            "message": f"Scaricamento {plugin.name}...",
                                        }
                                    )
                                    last_emit_t = now_t

                if temp_path is None or not temp_path.exists():
                    raise ValueError("Download interrotto: file temporaneo mancante")

                if final_path.exists():
                    final_path.unlink()
                temp_path.rename(final_path)
                temp_path = None

                # Validate macOS binary magic bytes
                valid_bin, bin_reason = security.validate_macos_artifact(final_path)
                if not valid_bin:
                    final_path.unlink(missing_ok=True)
                    raise ValueError(f"Verifica file fallita: {bin_reason}")

                sha256 = security.compute_sha256(final_path)
                vt_status = await security.check_virustotal_hash(
                    sha256, settings.virustotal_api_key
                )
                if vt_status == "flagged":
                    final_path.unlink(missing_ok=True)
                    raise ValueError("VirusTotal ha segnalato questo file come sospetto. Rimosso.")

                size_bytes = final_path.stat().st_size
                database.update_plugin_fields(
                    plugin_id,
                    download_status=DownloadStatus.DOWNLOADED.value,
                    local_file_path=str(final_path),
                    file_size_bytes=size_bytes,
                    sha256=sha256,
                    virustotal_status=vt_status,
                    version=resolved_version,
                    last_error=None,
                )

                all_plugins = database.list_plugins()
                portable_export.export_manifest_and_guide(settings.download_dir, all_plugins)

                await event_bus.publish(
                    {
                        "type": "download_completed",
                        "plugin_id": plugin_id,
                        "status": DownloadStatus.DOWNLOADED.value,
                        "progress": 100,
                        "downloaded_mb": round(size_bytes / (1024 * 1024), 2),
                        "total_mb": round(size_bytes / (1024 * 1024), 2),
                        "message": f"{plugin.name} scaricato e verificato ({bin_reason})",
                    }
                )
            except Exception as exc:
                if temp_path is not None and temp_path.exists():
                    temp_path.unlink(missing_ok=True)
                err_msg = str(exc)
                database.update_plugin_fields(
                    plugin_id,
                    download_status=DownloadStatus.FAILED.value,
                    last_error=err_msg,
                )
                await event_bus.publish(
                    {
                        "type": "download_failed",
                        "plugin_id": plugin_id,
                        "status": DownloadStatus.FAILED.value,
                        "progress": 0,
                        "message": f"Errore download {plugin.name}: {err_msg}",
                    }
                )


download_manager = DownloadManager()
