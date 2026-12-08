"""Unit tests for backend.security ("Policy Bilanciata Pro")."""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

from backend import security


class TestDomainWhitelist:
    @pytest.mark.parametrize(
        "url",
        [
            "https://www.tokyodawn.net/tdr-nova/",
            "https://valhallaproduction.s3-us-west-2.amazonaws.com/freqecho/ValhallaFreqEchoOSX_1_2_8.dmg",
            "https://www.voxengo.com/files/VoxengoSPAN_324_Mac_AU_AAX_VST_setup.dmg",
            "https://www.auburnsounds.com/downloads/Graillon-FREE-2.5.zip",
            "https://objects.githubusercontent.com/github-production-release-asset/12345",
            "https://release-assets.githubusercontent.com/asset.dmg",
        ],
    )
    def test_allows_official_vendor_domains(self, url: str) -> None:
        ok, reason = security.is_url_allowed(url)
        assert ok is True, f"Expected allowed for {url}, got: {reason}"

    @pytest.mark.parametrize(
        "url",
        [
            "https://evil-free-vst.example.com/plugin.dmg",
            "https://tokyodawn.net.phishing.example/nova.dmg",
            "http://www.voxengo.com/files/VoxengoSPAN.dmg",  # HTTP not HTTPS
            "ftp://www.voxengo.com/files/VoxengoSPAN.dmg",
            "",
        ],
    )
    def test_blocks_untrusted_or_non_https_domains(self, url: str) -> None:
        ok, _ = security.is_url_allowed(url)
        assert ok is False

    def test_redirect_chain_blocks_evil_final_host(self) -> None:
        ok, reason = security.validate_redirect_chain(
            "https://www.voxengo.com/files/span.dmg",
            "https://malware-cdn.evil.example/payload.dmg",
        )
        assert ok is False
        assert "Final redirect URL rejected" in reason

    def test_redirect_chain_allows_trusted_hosts(self) -> None:
        ok, _ = security.validate_redirect_chain(
            "https://github.com/surge-synthesizer/surge/releases/download/v1.3/surge.dmg",
            "https://objects.githubusercontent.com/release/surge.dmg",
        )
        assert ok is True


class TestGitHubOrgGate:
    @pytest.mark.parametrize(
        "org_repo",
        [
            "surge-synthesizer/surge",
            "sdatkinson/NeuralAmpModelerPlugin",
            "Chowdhury-DSP/BYOD",
            "michaelwillis/dragonfly-reverb",
        ],
    )
    def test_allows_verified_github_orgs(self, org_repo: str) -> None:
        ok_repo, reason = security.validate_github_repo(org_repo, stars=1200)
        assert ok_repo is True, reason

        ok_url, url_reason = security.is_url_allowed(
            f"https://github.com/{org_repo}/releases/download/v1.0/plugin-macOS.dmg"
        )
        assert ok_url is True, url_reason

    @pytest.mark.parametrize(
        "org_repo",
        [
            "evil-user/free-vst",
            "random-org/cracked-au",
            "unverified/synth",
        ],
    )
    def test_blocks_untrusted_github_orgs(self, org_repo: str) -> None:
        ok_repo, _ = security.validate_github_repo(org_repo, stars=9999)
        assert ok_repo is False

        ok_url, _ = security.is_url_allowed(
            f"https://github.com/{org_repo}/releases/download/v1.0/plugin.dmg"
        )
        assert ok_url is False

    def test_enforces_minimum_stars_when_provided(self) -> None:
        ok_low, reason = security.validate_github_repo("surge-synthesizer/surge", stars=120)
        assert ok_low is False
        assert "stars" in reason

        ok_none, _ = security.validate_github_repo("surge-synthesizer/surge", stars=None)
        assert ok_none is True


class TestTrialOrPaidFilter:
    @pytest.mark.parametrize(
        "text",
        [
            "Download the 7-day trial for macOS",
            "Try our new compressor free for 14 days!",
            "Free 30-day demo version available",
            "Limited-time free offer ends Friday",
            "Get it free for a time-limited promo",
            "Intro price $19 — save 50% off until Monday",
            "Monthly subscription plugin bundle",
        ],
    )
    def test_rejects_trial_demo_and_limited_time(self, text: str) -> None:
        assert security.is_trial_or_paid_text(text) is True

    @pytest.mark.parametrize(
        "text",
        [
            "Permanent 100% freeware macOS Apple Silicon Audio Unit equalizer",
            "Open-source GPL-3.0 synthesizer for Logic Pro and Ableton Live",
            "Valhalla Supermassive — Free delay and reverb plugin",
            "",
        ],
    )
    def test_allows_permanent_freeware(self, text: str) -> None:
        assert security.is_trial_or_paid_text(text) is False


class TestMacOSArtifactValidation:
    def test_accepts_valid_zip(self, tmp_path: Path) -> None:
        f = tmp_path / "plugin.zip"
        f.write_bytes(b"PK\x03\x04" + b"\x00" * 512)
        ok, reason = security.validate_macos_artifact(f)
        assert ok is True
        assert reason == "valid_zip"

    def test_accepts_valid_pkg(self, tmp_path: Path) -> None:
        f = tmp_path / "installer.pkg"
        f.write_bytes(b"xar!" + b"\x00" * 512)
        ok, reason = security.validate_macos_artifact(f)
        assert ok is True
        assert reason == "valid_pkg"

    def test_accepts_valid_dmg_koly_trailer(self, tmp_path: Path) -> None:
        f = tmp_path / "installer.dmg"
        trailer = b"koly" + b"\x00" * 508
        f.write_bytes(b"\x00" * 1024 + trailer)
        ok, reason = security.validate_macos_artifact(f)
        assert ok is True
        assert reason == "valid_dmg_udif"

    def test_rejects_html_disguised_as_dmg(self, tmp_path: Path) -> None:
        f = tmp_path / "fake.dmg"
        f.write_bytes(b"<!DOCTYPE html><html><body>Login required</body></html>" + b" " * 200)
        ok, reason = security.validate_macos_artifact(f)
        assert ok is False
        assert "HTML" in reason

    def test_rejects_html_tag_without_doctype(self, tmp_path: Path) -> None:
        f = tmp_path / "fake2.dmg"
        f.write_bytes(b"  <html><head><title>403</title></head></html>" + b" " * 200)
        ok, reason = security.validate_macos_artifact(f)
        assert ok is False
        assert "HTML" in reason

    def test_rejects_windows_pe_disguised_as_dmg(self, tmp_path: Path) -> None:
        f = tmp_path / "windows_setup.dmg"
        f.write_bytes(b"MZ\x90\x00" + b"\x00" * 600)
        ok, reason = security.validate_macos_artifact(f)
        assert ok is False
        assert "Windows PE" in reason

    def test_rejects_empty_file(self, tmp_path: Path) -> None:
        f = tmp_path / "empty.dmg"
        f.write_bytes(b"")
        ok, reason = security.validate_macos_artifact(f)
        assert ok is False
        assert "Empty" in reason


def test_compute_sha256(tmp_path: Path) -> None:
    payload = b"poppunk-au-studio-manager-test-payload"
    f = tmp_path / "sample.bin"
    f.write_bytes(payload)
    expected = hashlib.sha256(payload).hexdigest()
    assert security.compute_sha256(f) == expected
