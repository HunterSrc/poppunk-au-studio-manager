---
name: freeware-plugin-security-audit
description: >-
  Use this skill whenever adding a new plugin or download source, approving a
  discovery candidate, updating backend/security.py, or verifying macOS installer
  authenticity, anti-trial rules, GitHub org trustworthiness, and Apple signatures.
---

# Freeware Plugin Security & Anti-Trial Audit ("Policy Bilanciata Pro")

This skill enforces the strict security and quality gates of **PopPunk AU Studio Manager**.

## 1. Hard Exclusions (Never Violate)
- **ZERO Time-Limited Trials / Demos**: Reject any plugin or discovery item containing trial/demo/expiring indicators (`trial`, `demo`, `7-day`, `14-day`, `30-day`, `limited time`, `expired`, `intro price`, `save %`, `off until`). Only 100% permanent freeware or permanent free tiers (e.g., *SSD5 Free*, *TONEX CS Free Unlimited*, *Vital Basic*) are allowed.
- **ZERO Unreviewed / Unknown Plugins**: Every catalog entry must cite established community/press sources (`Bedroom Producers Blog`, `KVR Audio`, `Rekkerd`, `URM Academy`, `Nail The Mix`, `Gearspace`, `Reddit r/audioengineering`).
- **ZERO Arbitrary GitHub Repos**: Block all GitHub downloads by default. Allow ONLY vetted high-reputation audio organizations in `VERIFIED_GITHUB_ORGS` (`surge-synthesizer`, `sdatkinson`, `Chowdhury-DSP`, `michaelwillis`) with minimum star count (`>= 500`) and official non-prerelease macOS assets.
- **ZERO Auth/CAPTCHA Bypass**: Never scrape past login walls, Cloudflare challenges, or email forms. If a free plugin requires a free account, $0 checkout, or vendor manager (e.g., Analog Obsession Patreon, IK Product Manager, Spitfire App), classify it honestly as `tier="account"`, `download_source_type="account_portal"` with its official page URL.

## 2. Domain & Redirect Verification
- Every direct download URL AND its final HTTP redirect destination must match `ALLOWED_VENDOR_DOMAINS` in `backend/security.py`.
- Always enforce HTTPS.
- Before marking a plugin as `tier="direct"`, verify with a live `HEAD`/`GET` request that the response returns a real binary installer (not an HTML landing page or 403/404).

## 3. Binary Integrity & Malware Checks (Cross-Platform)
Run on every downloaded file before moving it out of `.part` into `downloads/`:
1. **Magic Bytes Validation** (`backend/security.py:validate_macos_artifact`):
   - `.zip` → starts with `PK\x03\x04`
   - `.pkg` → starts with `xar!`
   - `.dmg` → UDIF `koly` trailer (last 512 bytes) or valid bzip2/zlib/UDIF header
   - `.tar.gz` → starts with `\x1f\x8b`
   - **Explicitly REJECT**: HTML (`<!doctype`, `<html`), Windows PE (`MZ`), or empty files.
2. **SHA-256 Digest**: Compute and persist SHA-256 in SQLite and `downloads/manifest.json`.
3. **Optional VirusTotal v3 Lookup**: Query `GET /api/v3/files/{sha256}` using the user's free API key (never upload binaries automatically).

## 4. Verified macOS Signature & Notarization Checks
On macOS (`backend/macos_bridge.py` or manual audit), use these verified native commands depending on artifact type:
- **`.pkg` installers** (`codesign` does not inspect flat `.pkg` files):
  ```bash
  pkgutil --check-signature /path/to/installer.pkg
  spctl --assess --verbose --type install /path/to/installer.pkg
  ```
- **`.dmg` disk images**:
  ```bash
  spctl --assess --verbose --type open /path/to/image.dmg
  xcrun stapler validate /path/to/image.dmg
  ```
- **`.app` / `.component` bundles**:
  ```bash
  codesign -vvv --deep --strict /path/to/Bundle.app
  spctl --assess --verbose --type exec /path/to/Bundle.app
  ```
*(Expect `accepted` + `source=Notarized Developer ID` or `Developer ID Installer` with trusted timestamp).*
