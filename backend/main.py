"""FastAPI entry point and REST + SSE API for PopPunk AU Studio Manager."""

from __future__ import annotations

import json
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, Optional

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles

from backend import (
    catalog_seed,
    database,
    discovery,
    macos_bridge,
    portable_export,
    scheduler,
)
from backend.downloader import download_manager, event_bus
from backend.models import DownloadStatus, PluginTier, SettingsUpdate

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
_FRONTEND_DIR = _PROJECT_ROOT / "frontend"


def _ensure_initialized() -> None:
    database.init_db()
    database.seed_catalog(catalog_seed.get_seed_plugins())


@asynccontextmanager
async def lifespan(_: FastAPI):
    _ensure_initialized()
    settings = database.get_settings()
    portable_export.export_manifest_and_guide(
        settings.download_dir, database.list_plugins()
    )
    scheduler.start_scheduler()
    try:
        yield
    finally:
        scheduler.stop_scheduler()


app = FastAPI(
    title="PopPunk AU Studio Manager",
    version="1.0.0",
    description="Cross-platform macOS Apple Silicon (.component) freeware AU studio manager",
    lifespan=lifespan,
)

if _FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(_FRONTEND_DIR)), name="static")


@app.get("/")
async def serve_index():
    index_path = _FRONTEND_DIR / "index.html"
    if index_path.exists():
        return FileResponse(str(index_path))
    return JSONResponse(
        {
            "app": "PopPunk AU Studio Manager",
            "status": "backend_ready",
            "message": "frontend/index.html non ancora presente.",
        }
    )


def _compute_total_disk_mb(download_dir: str) -> float:
    root = Path(download_dir)
    if not root.exists():
        return 0.0
    total = 0
    for p in root.rglob("*"):
        if p.is_file() and not p.name.endswith(".part"):
            try:
                total += p.stat().st_size
            except OSError:
                pass
    return round(total / (1024 * 1024), 2)


@app.get("/api/status")
async def get_status() -> dict[str, Any]:
    _ensure_initialized()
    os_platform, os_mode = macos_bridge.get_platform_info()
    plugins = database.list_plugins()
    pending = database.list_discoveries(status="pending")
    settings = database.get_settings()

    return {
        "os_platform": os_platform,
        "os_mode": os_mode,
        "total_plugins": len(plugins),
        "tier_a_count": sum(1 for p in plugins if p.tier == PluginTier.DIRECT.value),
        "tier_b_count": sum(1 for p in plugins if p.tier == PluginTier.ACCOUNT.value),
        "downloaded_count": sum(
            1 for p in plugins if p.download_status == DownloadStatus.DOWNLOADED.value
        ),
        "installed_count": sum(1 for p in plugins if p.installed_on_mac),
        "pending_discoveries": len(pending),
        "active_downloads": download_manager.active_count(),
        "download_dir": settings.download_dir,
        "scheduler_running": scheduler.is_running(),
        "next_check_iso": scheduler.get_next_run_iso(),
        "total_disk_mb": _compute_total_disk_mb(settings.download_dir),
    }


@app.get("/api/plugins")
async def get_plugins(
    category: Optional[str] = Query(default=None),
    tier: Optional[str] = Query(default=None),
    status: Optional[str] = Query(default=None),
    search: Optional[str] = Query(default=None),
) -> dict[str, Any]:
    _ensure_initialized()
    plugins = database.list_plugins(
        category=category, tier=tier, status=status, search=search
    )
    return {"plugins": [p.model_dump() for p in plugins]}


@app.post("/api/plugins/{plugin_id}/download")
async def download_plugin(plugin_id: str) -> dict[str, Any]:
    _ensure_initialized()
    try:
        await download_manager.enqueue(plugin_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"status": "queued", "plugin_id": plugin_id}


@app.post("/api/downloads/start-all")
async def start_all_downloads() -> dict[str, Any]:
    _ensure_initialized()
    plugins = database.list_plugins(tier=PluginTier.DIRECT.value)
    queued_ids: list[str] = []
    for p in plugins:
        if p.download_status in (
            DownloadStatus.NOT_DOWNLOADED.value,
            DownloadStatus.FAILED.value,
        ):
            await download_manager.enqueue(p.id)
            queued_ids.append(p.id)
    return {"queued_ids": queued_ids, "count": len(queued_ids)}


@app.post("/api/plugins/{plugin_id}/toggle-installed")
async def toggle_installed(plugin_id: str) -> dict[str, Any]:
    _ensure_initialized()
    plugin = database.get_plugin(plugin_id)
    if plugin is None:
        raise HTTPException(status_code=404, detail=f"Plugin not found: {plugin_id}")
    updated = database.update_plugin_fields(
        plugin_id, installed_on_mac=not plugin.installed_on_mac
    )
    return {
        "plugin_id": plugin_id,
        "installed_on_mac": bool(updated.installed_on_mac if updated else False),
    }


@app.post("/api/plugins/{plugin_id}/open-installer")
async def open_plugin_installer(plugin_id: str) -> dict[str, Any]:
    _ensure_initialized()
    plugin = database.get_plugin(plugin_id)
    if plugin is None:
        raise HTTPException(status_code=404, detail=f"Plugin not found: {plugin_id}")
    ok, msg = macos_bridge.open_installer(plugin.local_file_path)
    return {"ok": ok, "message": msg}


@app.post("/api/macos/rescan-au")
async def rescan_au() -> dict[str, Any]:
    _ensure_initialized()
    plugins = database.list_plugins()
    return macos_bridge.rescan_au_components(plugins)


@app.get("/api/events")
async def sse_events() -> StreamingResponse:
    async def _gen():
        async for evt in event_bus.stream():
            yield f"data: {json.dumps(evt)}\n\n"

    return StreamingResponse(
        _gen(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


@app.get("/api/discoveries")
async def get_discoveries(status: Optional[str] = Query(default=None)) -> dict[str, Any]:
    _ensure_initialized()
    items = database.list_discoveries(status=status)
    return {"discoveries": [d.model_dump() for d in items]}


@app.post("/api/discoveries/scan-now")
async def scan_discoveries_now() -> dict[str, Any]:
    _ensure_initialized()
    return await discovery.scan_feeds()


@app.post("/api/discoveries/{discovery_id}/approve")
async def approve_discovery(discovery_id: int) -> dict[str, Any]:
    _ensure_initialized()
    try:
        cand, plugin = discovery.approve_candidate(discovery_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {
        "ok": True,
        "discovery": cand.model_dump(),
        "plugin": plugin.model_dump(),
    }


@app.post("/api/discoveries/{discovery_id}/dismiss")
async def dismiss_discovery(discovery_id: int) -> dict[str, Any]:
    _ensure_initialized()
    try:
        cand = discovery.dismiss_candidate(discovery_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return {"ok": True, "discovery": cand.model_dump()}


@app.get("/api/playbook")
async def get_playbook() -> dict[str, Any]:
    return catalog_seed.POPPUNK_PLAYBOOK.model_dump()


@app.get("/api/settings")
async def get_settings() -> dict[str, Any]:
    _ensure_initialized()
    return database.get_settings().model_dump()


@app.put("/api/settings")
async def put_settings(patch: SettingsUpdate) -> dict[str, Any]:
    _ensure_initialized()
    updated = database.update_settings(patch)
    if patch.check_interval_hours is not None:
        scheduler.reschedule(updated.check_interval_hours)
    return updated.model_dump()


@app.post("/api/export/guide")
async def export_guide() -> dict[str, Any]:
    _ensure_initialized()
    settings = database.get_settings()
    plugins = database.list_plugins()
    manifest_path, guide_path = portable_export.export_manifest_and_guide(
        settings.download_dir, plugins
    )
    await event_bus.publish(
        {
            "type": "export_updated",
            "message": "Manifest JSON e Guida Installazione Mac rigenerati.",
        }
    )
    return {
        "ok": True,
        "manifest_path": str(manifest_path),
        "guide_path": str(guide_path),
    }
