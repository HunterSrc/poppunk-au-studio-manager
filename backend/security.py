"""Security policy ("Policy Bilanciata Pro") for PopPunk AU Studio Manager."""

from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse

import httpx

ALLOWED_VENDOR_DOMAINS: frozenset[str] = frozenset(
    {
        # Official audio vendors & CDNs
        "tokyodawn.net",
        "www.tokyodawn.net",
        "valhalladsp.com",
        "valhallaproduction.s3-us-west-2.amazonaws.com",
        "valhallaproduction.s3.us-west-2.amazonaws.com",
        "klanghelm.com",
        "www.klanghelm.com",
        "auburnsounds.com",
        "www.auburnsounds.com",
        "xferrecords.com",
        "www.xferrecords.com",
        "voxengo.com",
        "www.voxengo.com",
        "youlean.co",
        "www.youlean.co",
        "cdn.youlean.co",
        "vennaudio.com",
        "www.vennaudio.com",
        "kilohearts.com",
        "www.kilohearts.com",
        "dl.kilohearts.com",
        "tseaudio.com",
        "www.tseaudio.com",
        "igniteamps.com",
        "www.igniteamps.com",
        "stltones.com",
        "www.stltones.com",
        "neuraldsp.com",
        "www.neuraldsp.com",
        "native-instruments.com",
        "www.native-instruments.com",
        "u-he.com",
        "dl.u-he.com",
        "vital.audio",
        "account.vital.audio",
        "spitfireaudio.com",
        "www.spitfireaudio.com",
        "meldaproduction.com",
        "www.meldaproduction.com",
        "polyversemusic.com",
        "www.polyversemusic.com",
        "slatedigital.com",
        "www.slatedigital.com",
        "softube.com",
        "www.softube.com",
        "orastron.com",
        "www.orastron.com",
        "fullbucket.de",
        "www.fullbucket.de",
        "airwindows.com",
        "www.airwindows.com",
        "bluecataudio.com",
        "www.bluecataudio.com",
        "tal-software.com",
        "www.tal-software.com",
        "audioassault.mx",
        "www.audioassault.mx",
        "analogobsession.com",
        "www.analogobsession.com",
        # Verified GitHub & release asset hosts
        "github.com",
        "objects.githubusercontent.com",
        "release-assets.githubusercontent.com",
        "github-releases.githubusercontent.com",
        # Verified SourceForge mirrors
        "sourceforge.net",
        "downloads.sourceforge.net",
        "master.dl.sourceforge.net",
    }
)

VERIFIED_GITHUB_ORGS: frozenset[str] = frozenset(
    {
        "surge-synthesizer",
        "sdatkinson",
        "Chowdhury-DSP",
        "michaelwillis",
    }
)

_TRIAL_OR_PAID_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\btrial\b", re.IGNORECASE),
    re.compile(r"\b\d+\s*-?\s*day(?:s)?\b", re.IGNORECASE),
    re.compile(r"\bdemo\b", re.IGNORECASE),
    re.compile(r"\blimited[- ]time\b", re.IGNORECASE),
    re.compile(r"\btime[- ]limited\b", re.IGNORECASE),
    re.compile(r"\bexpired\b", re.IGNORECASE),
    re.compile(r"\bintro(?:ductory)?\s+price\b", re.IGNORECASE),
    re.compile(r"\bsave\s+\d*\s*%", re.IGNORECASE),
    re.compile(r"\boff\s+until\b", re.IGNORECASE),
    re.compile(r"\bsubscription\b", re.IGNORECASE),
    re.compile(r"\brent-to-own\b", re.IGNORECASE),
)

_HTML_SIGNATURES: tuple[bytes, ...] = (
    b"<!doctype",
    b"<html",
    b"<head",
    b"<body",
    b"<?xml",
)


def is_trial_or_paid_text(text: str) -> bool:
    """Return True if text indicates a trial, demo, or time-limited paid offer."""
    if not text:
        return False
    return any(pattern.search(text) for pattern in _TRIAL_OR_PAID_PATTERNS)


def is_url_allowed(url: str) -> tuple[bool, str]:
    """Validate URL scheme, host against ALLOWED_VENDOR_DOMAINS, and GitHub orgs."""
    if not url:
        return False, "Empty URL"

    parsed = urlparse(url)
    if parsed.scheme.lower() != "https":
        return False, f"Disallowed URL scheme: {parsed.scheme!r} (https required)"

    host = (parsed.hostname or "").lower().strip(".")
    if not host:
        return False, "Missing hostname"

    if host not in ALLOWED_VENDOR_DOMAINS:
        return False, f"Domain {host!r} is not in ALLOWED_VENDOR_DOMAINS"

    if host == "github.com":
        parts = [p for p in parsed.path.split("/") if p]
        if not parts or parts[0] not in VERIFIED_GITHUB_ORGS:
            org = parts[0] if parts else ""
            return False, f"GitHub org {org!r} is not in VERIFIED_GITHUB_ORGS"

    return True, "ok"


def validate_redirect_chain(initial_url: str, final_url: str) -> tuple[bool, str]:
    """Validate both initial and final redirect URL hosts against the whitelist."""
    ok_init, reason_init = is_url_allowed(initial_url)
    if not ok_init:
        return False, f"Initial URL rejected: {reason_init}"

    ok_final, reason_final = is_url_allowed(final_url)
    if not ok_final:
        return False, f"Final redirect URL rejected: {reason_final}"

    return True, "ok"


def validate_github_repo(
    repo: str,
    stars: Optional[int] = None,
    min_stars: int = 500,
) -> tuple[bool, str]:
    """Ensure a GitHub repo belongs to VERIFIED_GITHUB_ORGS and meets star threshold."""
    parts = [p for p in (repo or "").strip().split("/") if p]
    if len(parts) != 2:
        return False, f"Invalid GitHub repo format: {repo!r}"

    org = parts[0]
    if org not in VERIFIED_GITHUB_ORGS:
        return False, f"GitHub org {org!r} is not in VERIFIED_GITHUB_ORGS"

    if stars is not None and stars < min_stars:
        return False, f"GitHub repo {repo!r} has {stars} stars (< {min_stars})"

    return True, "ok"


def validate_macos_artifact(file_path: Path | str) -> tuple[bool, str]:
    """Verify downloaded file is a real macOS archive/installer via magic bytes."""
    path = Path(file_path)
    if not path.exists() or not path.is_file():
        return False, "File does not exist"

    size = path.stat().st_size
    if size == 0:
        return False, "Empty file (0 bytes)"
    if size < 128:
        return False, f"File too small ({size} bytes)"

    with path.open("rb") as fh:
        header = fh.read(512)
        tail = b""
        if size >= 512:
            fh.seek(-512, 2)
            tail = fh.read(512)

    lower_header = header.lstrip().lower()
    if any(lower_header.startswith(sig) for sig in _HTML_SIGNATURES):
        return False, "Rejected HTML/XML response instead of binary installer"

    if header.startswith(b"MZ"):
        return False, "Rejected Windows PE executable (MZ header)"

    suffix = "".join(path.suffixes).lower()
    if suffix.endswith(".tar.gz") or suffix.endswith(".tgz"):
        if header.startswith(b"\x1f\x8b"):
            return True, "valid_tar_gz"
        return False, "Invalid gzip magic bytes for .tar.gz/.tgz"

    ext = path.suffix.lower()
    if ext == ".zip":
        if header.startswith((b"PK\x03\x04", b"PK\x05\x06")):
            return True, "valid_zip"
        return False, "Invalid ZIP magic bytes (expected PK\\x03\\x04)"

    if ext == ".pkg":
        if header.startswith(b"xar!"):
            return True, "valid_pkg"
        return False, "Invalid macOS PKG magic bytes (expected xar!)"

    if ext == ".dmg":
        # UDIF DMGs end with a 512-byte trailer starting with 'koly',
        # or may start with bzip2 ('BZh') or zlib ('\x78\x9c' / '\x78\x01' / '\x78\xda').
        if tail.startswith(b"koly") or b"koly" in tail:
            return True, "valid_dmg_udif"
        if header.startswith((b"BZh", b"\x78\x9c", b"\x78\x01", b"\x78\xda")):
            return True, "valid_dmg_compressed"
        return False, "Invalid DMG magic bytes (missing koly trailer or compressed header)"

    return False, f"Unsupported macOS artifact extension: {ext!r}"


def compute_sha256(file_path: Path | str) -> str:
    """Compute SHA-256 hex digest of a file."""
    path = Path(file_path)
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


async def check_virustotal_hash(sha256: str, api_key: str) -> str:
    """Query VirusTotal v3 API for a file hash.

    Returns one of: 'clean', 'flagged', 'not_checked', 'unavailable'.
    """
    if not api_key or not api_key.strip():
        return "not_checked"

    url = f"https://www.virustotal.com/api/v3/files/{sha256}"
    headers = {"x-apikey": api_key.strip()}
    try:
        async with httpx.AsyncClient(timeout=15.0) as client:
            resp = await client.get(url, headers=headers)
        if resp.status_code == 200:
            data = resp.json()
            stats = (
                data.get("data", {})
                .get("attributes", {})
                .get("last_analysis_stats", {})
            )
            malicious = int(stats.get("malicious", 0))
            suspicious = int(stats.get("suspicious", 0))
            return "flagged" if (malicious > 0 or suspicious > 0) else "clean"
        if resp.status_code == 404:
            return "not_checked"
        return "unavailable"
    except Exception:
        return "unavailable"
