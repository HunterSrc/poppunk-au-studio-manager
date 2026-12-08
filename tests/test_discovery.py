"""Tests for RSS/Atom discovery scanner, trial filtering, deduplication, and approval."""

from __future__ import annotations

import asyncio
from pathlib import Path
from types import SimpleNamespace

import pytest

from backend import database, discovery


MOCK_RSS_FEED = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Mock Audio Freeware Feed</title>
    <item>
      <title>PunkDrive Free Guitar Amp AU for macOS Apple Silicon</title>
      <link>https://example-news.test/punkdrive-free-amp</link>
      <description>A permanent freeware guitar amp simulator plugin in AU and VST3 formats for macOS.</description>
    </item>
    <item>
      <title>MegaComp 14-Day Free Trial Released</title>
      <link>https://example-news.test/megacomp-trial</link>
      <description>Download the 14-day trial demo of MegaComp for macOS AU.</description>
    </item>
    <item>
      <title>FlashSynth Limited-Time Free Promo</title>
      <link>https://example-news.test/flashsynth-promo</link>
      <description>Save 100% off until Sunday on this macOS AU synth plugin.</description>
    </item>
    <item>
      <title>Paid Mastering Suite Review</title>
      <link>https://example-news.test/paid-mastering</link>
      <description>An in-depth review of a commercial $299 mastering plugin.</description>
    </item>
  </channel>
</rss>
"""


class _FakeAsyncClient:
    def __init__(self, *args, **kwargs):
        pass

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, tb):
        return False

    async def get(self, url: str):
        return SimpleNamespace(status_code=200, text=MOCK_RSS_FEED)


@pytest.fixture
def isolated_db(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    db_file = tmp_path / "test_discovery.db"
    database.init_db(db_file)
    monkeypatch.setattr(
        discovery,
        "DISCOVERY_FEEDS",
        [("Mock Feed", "https://example-news.test/feed.xml")],
    )
    monkeypatch.setattr(discovery.httpx, "AsyncClient", _FakeAsyncClient)
    return db_file


def test_scan_feeds_filters_trials_deduplicates_and_never_auto_downloads(isolated_db: Path) -> None:
    result_first = asyncio.run(discovery.scan_feeds())
    assert result_first["scanned_feeds"] == 1
    assert result_first["new_candidates"] == 1
    assert result_first["rejected_trials"] == 2

    # Must land in pending and never auto-insert or auto-download into plugins catalog
    pending = database.list_discoveries(status="pending")
    assert len(pending) == 1
    assert pending[0].title == "PunkDrive Free Guitar Amp AU for macOS Apple Silicon"
    assert pending[0].status == "pending"
    assert pending[0].category_guess == "03_AmpSim_Chitarra_Basso"
    assert database.list_plugins() == []

    # Second scan must deduplicate by URL
    result_second = asyncio.run(discovery.scan_feeds())
    assert result_second["scanned_feeds"] == 1
    assert result_second["new_candidates"] == 0
    assert result_second["rejected_trials"] == 2
    assert len(database.list_discoveries(status="pending")) == 1


def test_approve_and_dismiss_candidates(isolated_db: Path) -> None:
    asyncio.run(discovery.scan_feeds())
    pending = database.list_discoveries(status="pending")
    cand_id = pending[0].id
    assert cand_id is not None

    approved_cand, plugin = discovery.approve_candidate(cand_id)
    assert approved_cand.status == "approved"
    assert plugin.id.startswith("disc-")
    assert plugin.tier == "account"  # Safe default when no direct whitelisted download URL
    assert database.get_plugin(plugin.id) is not None

    # Dismissing another candidate
    other_id = database.add_discovery(
        discovery.DiscoveryCandidate(
            title="Another Free Synth AU",
            vendor="Mock Feed",
            source_feed="Mock Feed",
            url="https://example-news.test/another-free-synth",
            summary="Freeware synth for macOS",
            category_guess="01_Produzione",
            status="pending",
            discovered_at="2026-01-01T00:00:00+00:00",
        )
    )
    assert other_id is not None
    dismissed = discovery.dismiss_candidate(other_id)
    assert dismissed.status == "dismissed"
