"""Integration tests for FastAPI REST endpoints, settings, and simulated download flow."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path

import httpx
import pytest
from fastapi.testclient import TestClient

from backend import catalog_seed, database, downloader, main, security
from backend.models import SettingsUpdate


@pytest.fixture
def isolated_env(tmp_path: Path):
    """Isolate SQLite DB and download directory for each test."""
    db_path = tmp_path / "studio_test.db"
    dl_dir = tmp_path / "downloads"
    dl_dir.mkdir(parents=True, exist_ok=True)

    prev_db = database.get_db_path()
    database.init_db(db_path)
    database.seed_catalog(catalog_seed.get_seed_plugins())
    database.update_settings(SettingsUpdate(download_dir=str(dl_dir)))

    try:
        yield {"db_path": db_path, "dl_dir": dl_dir}
    finally:
        database.set_db_path(prev_db)


def test_core_rest_endpoints(isolated_env: dict[str, Path]) -> None:
    dl_dir = isolated_env["dl_dir"]

    with TestClient(main.app) as client:
        # GET /
        r_root = client.get("/")
        assert r_root.status_code == 200
        assert "PopPunk AU Studio Manager" in r_root.text

        # GET /api/status
        r_status = client.get("/api/status")
        assert r_status.status_code == 200
        status = r_status.json()
        for key in (
            "os_platform",
            "os_mode",
            "total_plugins",
            "tier_a_count",
            "tier_b_count",
            "downloaded_count",
            "installed_count",
            "pending_discoveries",
            "active_downloads",
            "download_dir",
            "scheduler_running",
            "total_disk_mb",
        ):
            assert key in status
        assert status["total_plugins"] == 28
        assert status["tier_a_count"] >= 10
        assert status["tier_b_count"] >= 1

        # GET /api/plugins + filters
        r_all = client.get("/api/plugins")
        assert r_all.status_code == 200
        all_plugins = r_all.json()["plugins"]
        assert len(all_plugins) == 28

        r_cat = client.get("/api/plugins", params={"category": "01_Produzione"})
        assert r_cat.status_code == 200
        assert all(p["category"] == "01_Produzione" for p in r_cat.json()["plugins"])
        assert len(r_cat.json()["plugins"]) > 0

        r_tier = client.get("/api/plugins", params={"tier": "direct"})
        assert r_tier.status_code == 200
        assert all(p["tier"] == "direct" for p in r_tier.json()["plugins"])

        r_search = client.get("/api/plugins", params={"search": "Valhalla"})
        assert r_search.status_code == 200
        assert any("Valhalla" in p["name"] for p in r_search.json()["plugins"])

        # GET /api/playbook
        r_pb = client.get("/api/playbook")
        assert r_pb.status_code == 200
        pb = r_pb.json()
        assert pb["title"]
        assert len(pb["sections"]) >= 5

        # GET /api/discoveries
        r_disc = client.get("/api/discoveries")
        assert r_disc.status_code == 200
        assert "discoveries" in r_disc.json()

        # GET & PUT /api/settings
        r_set = client.get("/api/settings")
        assert r_set.status_code == 200
        assert r_set.json()["download_dir"] == str(dl_dir)

        r_put = client.put(
            "/api/settings",
            json={"check_interval_hours": 12, "max_concurrent_downloads": 2},
        )
        assert r_put.status_code == 200
        assert r_put.json()["check_interval_hours"] == 12
        assert r_put.json()["max_concurrent_downloads"] == 2

        # POST /api/export/guide
        r_exp = client.post("/api/export/guide")
        assert r_exp.status_code == 200
        exp = r_exp.json()
        assert exp["ok"] is True
        assert Path(exp["manifest_path"]).exists()
        assert Path(exp["guide_path"]).exists()

        # POST /api/plugins/{id}/toggle-installed
        r_tog1 = client.post("/api/plugins/valhalla-freqecho/toggle-installed")
        assert r_tog1.status_code == 200
        assert r_tog1.json()["installed_on_mac"] is True

        r_tog2 = client.post("/api/plugins/valhalla-freqecho/toggle-installed")
        assert r_tog2.status_code == 200
        assert r_tog2.json()["installed_on_mac"] is False

        # 400 when attempting to download Tier B (account) plugin
        tier_b_plugin = next(p for p in all_plugins if p["tier"] == "account")
        r_tier_b = client.post(f"/api/plugins/{tier_b_plugin['id']}/download")
        assert r_tier_b.status_code == 400

        # 404 on nonexistent plugin
        r_404 = client.post("/api/plugins/nonexistent-plugin-xyz/download")
        assert r_404.status_code == 404


def test_simulated_download_updates_db_manifest_and_guide(
    isolated_env: dict[str, Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    dl_dir = isolated_env["dl_dir"]
    fake_dmg_bytes = b"\x00" * 2048 + b"koly" + b"\x00" * 508

    class _FakeStreamResp:
        def __init__(self, url: str):
            self.status_code = 200
            self.url = httpx.URL(url)
            self.headers = httpx.Headers(
                {"content-length": str(len(fake_dmg_bytes))}
            )

        async def __aenter__(self):
            return self

        async def __aexit__(self, exc_type, exc, tb):
            return False

        async def aiter_bytes(self, chunk_size: int = 65536):
            yield fake_dmg_bytes

    class _FakeAsyncClient:
        def __init__(self, *args, **kwargs):
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, exc_type, exc, tb):
            return False

        def stream(self, method: str, url: str):
            return _FakeStreamResp(url)

    monkeypatch.setattr(downloader.httpx, "AsyncClient", _FakeAsyncClient)

    async def _run() -> None:
        mgr = downloader.DownloadManager()
        await mgr.enqueue("valhalla-freqecho")
        task = mgr._active_tasks["valhalla-freqecho"]
        await task

    asyncio.run(_run())

    plugin = database.get_plugin("valhalla-freqecho")
    assert plugin is not None
    assert plugin.download_status == "downloaded"
    assert plugin.local_file_path is not None
    local_path = Path(plugin.local_file_path)
    assert local_path.exists()
    assert plugin.file_size_bytes == len(fake_dmg_bytes)

    ok_art, reason = security.validate_macos_artifact(local_path)
    assert ok_art is True, reason
    assert plugin.sha256 == security.compute_sha256(local_path)

    manifest_path = dl_dir / "manifest.json"
    guide_path = dl_dir / "GUIDA_INSTALLAZIONE_MAC.md"
    assert manifest_path.exists()
    assert guide_path.exists()

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["downloaded_count"] == 1
    entry = next(p for p in manifest["plugins"] if p["id"] == "valhalla-freqecho")
    assert entry["download_status"] == "downloaded"
    assert entry["sha256"] == plugin.sha256

    guide_text = guide_path.read_text(encoding="utf-8")
    assert plugin.sha256 in guide_text
    assert "Valhalla FreqEcho" in guide_text
