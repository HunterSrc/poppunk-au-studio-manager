"""RSS/feed discovery scanner for new permanent freeware macOS AU plugins."""

from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Any

import feedparser
import httpx

from backend import database, security
from backend.downloader import event_bus
from backend.models import (
    DiscoveryCandidate,
    DownloadSourceType,
    PluginCategory,
    PluginRecord,
    PluginTier,
)

DISCOVERY_FEEDS: list[tuple[str, str]] = [
    ("Bedroom Producers Blog", "https://bedroomproducersblog.com/feed/"),
    ("Rekkerd", "https://rekkerd.org/feed/"),
    ("GitHub: Surge XT", "https://github.com/surge-synthesizer/surge/releases.atom"),
    ("GitHub: Neural Amp Modeler", "https://github.com/sdatkinson/NeuralAmpModelerPlugin/releases.atom"),
    ("GitHub: Chowdhury BYOD", "https://github.com/Chowdhury-DSP/BYOD/releases.atom"),
]


def _utc_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _strip_html(text: str) -> str:
    cleaned = re.sub(r"<[^>]+>", " ", text or "")
    return re.sub(r"\s+", " ", cleaned).strip()


def _guess_category(text: str) -> str:
    lower = text.lower()
    if any(k in lower for k in ("amp", "guitar", "bass", "cabinet", "ir loader", "overdrive", "distortion", "pedal")):
        return PluginCategory.AMPSIM.value
    if any(k in lower for k in ("synth", "synthesizer", "sampler", "piano", "drum", "instrument", "strings", "choir")):
        return PluginCategory.PRODUZIONE.value
    return PluginCategory.MIXAGGIO.value


def _is_relevant_freeware(title: str, summary: str) -> bool:
    combined = f"{title} {summary}".lower()
    has_free = any(k in combined for k in ("free", "freeware", "open source", "open-source", "gratuit"))
    has_mac_or_plugin = any(
        k in combined
        for k in ("au", "audio unit", "mac", "macos", "apple silicon", "plugin", "vst")
    )
    return has_free and has_mac_or_plugin


async def scan_feeds() -> dict[str, Any]:
    """Scan curated RSS feeds for permanent freeware macOS AU candidates."""
    scanned_feeds = 0
    new_candidates = 0
    rejected_trials = 0

    async with httpx.AsyncClient(
        follow_redirects=True,
        timeout=15.0,
        headers={"User-Agent": "PopPunkAUStudio/1.0"},
    ) as client:
        for feed_name, feed_url in DISCOVERY_FEEDS:
            try:
                resp = await client.get(feed_url)
                if resp.status_code >= 400:
                    continue
                scanned_feeds += 1
                parsed = feedparser.parse(resp.text)
                for entry in parsed.entries[:25]:
                    title = _strip_html(getattr(entry, "title", "") or "")
                    link = (getattr(entry, "link", "") or "").strip()
                    summary = _strip_html(getattr(entry, "summary", "") or "")[:400]
                    if not title or not link:
                        continue

                    combined = f"{title} {summary}"
                    if security.is_trial_or_paid_text(combined):
                        rejected_trials += 1
                        continue

                    if not feed_name.startswith("GitHub:") and not _is_relevant_freeware(title, summary):
                        continue

                    candidate = DiscoveryCandidate(
                        title=title,
                        vendor=feed_name,
                        source_feed=feed_name,
                        url=link,
                        download_url=None,
                        summary=summary,
                        category_guess=_guess_category(combined),
                        status="pending",
                        discovered_at=_utc_iso(),
                    )
                    inserted_id = database.add_discovery(candidate)
                    if inserted_id is not None:
                        new_candidates += 1
            except Exception:
                continue

    await event_bus.publish(
        {
            "type": "discovery_scan",
            "message": (
                f"Scansione completata: {scanned_feeds} feed, "
                f"{new_candidates} nuovi candidati, {rejected_trials} trial/demo scartati."
            ),
        }
    )

    return {
        "scanned_feeds": scanned_feeds,
        "new_candidates": new_candidates,
        "rejected_trials": rejected_trials,
    }


def approve_candidate(discovery_id: int) -> tuple[DiscoveryCandidate, PluginRecord]:
    """Approve a pending discovery candidate and promote it into the plugin catalog."""
    candidate = database.get_discovery(discovery_id)
    if candidate is None:
        raise KeyError(f"Discovery {discovery_id} not found")

    if security.is_trial_or_paid_text(f"{candidate.title} {candidate.summary}"):
        database.update_discovery_status(
            discovery_id, "rejected_trial", "Rejected by trial/demo policy"
        )
        raise ValueError("Candidate rejected by Policy Bilanciata Pro (trial/demo detected).")

    slug = re.sub(r"[^a-z0-9]+", "-", candidate.title.lower()).strip("-")[:48]
    plugin_id = f"disc-{slug}-{discovery_id}"

    dl_url = candidate.download_url or candidate.url
    ok_direct, _ = security.is_url_allowed(dl_url)
    tier = PluginTier.DIRECT.value if (candidate.download_url and ok_direct) else PluginTier.ACCOUNT.value
    source_type = (
        DownloadSourceType.DIRECT_URL.value
        if tier == PluginTier.DIRECT.value
        else DownloadSourceType.ACCOUNT_PORTAL.value
    )

    plugin = PluginRecord(
        id=plugin_id,
        name=candidate.title,
        vendor=candidate.vendor,
        category=candidate.category_guess,
        subcategory="Discovered Freeware",
        tier=tier,
        download_source_type=source_type,
        download_url=dl_url,
        official_page_url=candidate.url,
        docs_url=candidate.url,
        au_component_names=[],
        review_sources=[candidate.source_feed],
        apple_silicon_native=True,
        license_type="Freeware (Scoperto via RSS)",
        install_guide_mac=(
            "1. Apri la pagina ufficiale del plugin e scarica l'installer macOS (.dmg/.pkg/.zip).\n"
            "2. Verifica che contenga il componente Audio Unit (.component) per Apple Silicon."
        ),
        poppunk_usage_guide=candidate.summary or "Plugin freeware aggiunto dalla sezione Discovery.",
        tags=["discovered", "freeware"],
    )
    database.upsert_plugin(plugin)
    updated_disc = database.update_discovery_status(discovery_id, "approved")
    return updated_disc or candidate, plugin


def dismiss_candidate(discovery_id: int) -> DiscoveryCandidate:
    candidate = database.get_discovery(discovery_id)
    if candidate is None:
        raise KeyError(f"Discovery {discovery_id} not found")
    updated = database.update_discovery_status(discovery_id, "dismissed")
    return updated or candidate
