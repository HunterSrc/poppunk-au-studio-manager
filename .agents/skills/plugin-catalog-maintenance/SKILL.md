---
name: plugin-catalog-maintenance
description: >-
  Use this skill when adding or updating plugins in backend/catalog_seed.py,
  modifying RSS discovery feeds in backend/discovery.py, or verifying
  frontend-to-backend API/SSE contract alignment in PopPunk AU Studio Manager.
---

# PopPunk AU Studio Manager — Catalog & Maintenance Runbook

Use this runbook whenever extending or maintaining this repository (`d:\Projects\Plugin downloader`).

## 1. Adding a New Verified Plugin
1. **Audit first**: Apply `poppunk-mixing-playbook`, `macos-au-logic-compatibility`, and `freeware-plugin-security-audit`.
2. **Verify URL live** (if Tier A `direct`):
   - Check HTTP status `200`, `Content-Type`, and final redirect host using Python `httpx` in `.venv`.
   - If it redirects to a new vendor CDN, add the exact verified host to `ALLOWED_VENDOR_DOMAINS` in `backend/security.py`.
   - If it is a GitHub release, verify the org is in `VERIFIED_GITHUB_ORGS` and `releases/latest` exposes a macOS `.dmg`/`.pkg`/`.zip`.
   - If it requires login, email, $0 checkout, or a vendor manager, set `tier="account"` and `download_source_type="account_portal"`.
3. **Add entry to `backend/catalog_seed.py`**:
   - Use one of the exact category slugs: `"01_Produzione"`, `"02_Mixaggio"`, `"03_AmpSim_Chitarra_Basso"`.
   - Populate `official_page_url`, `docs_url`, `install_guide_mac`, `poppunk_usage_guide`, `review_sources`, and `au_component_names`.
   - Optionally link its `id` inside `POPPUNK_PLAYBOOK`.

## 2. Maintaining RSS / Atom Discovery Feeds
- Feeds live in `backend/discovery.py` (currently verified HTTP 200: `bedroomproducersblog.com/feed/`, `rekkerd.org/feed/`, and GitHub Releases Atom feeds for `surge-synthesizer/surge`, `sdatkinson/NeuralAmpModelerPlugin`, `Chowdhury-DSP/BYOD`).
- **Always test any new feed URL live** (`httpx.get` returns HTTP 200 and `feedparser.parse` yields `len(entries) > 0`) before committing.
- Never allow discovery items to auto-download; they must always enter SQLite with `status="pending"` for manual user approval.

## 3. Frontend ↔ Backend Contract Checklist
Before finishing any API or UI change, verify exact alignment between `backend/models.py` / `backend/main.py` and `frontend/app.js` / `frontend/index.html`:
- **Categories**: `01_Produzione`, `02_Mixaggio`, `03_AmpSim_Chitarra_Basso`.
- **Tiers**: `direct` (Tier A) and `account` (Tier B).
- **Plugin fields**: `official_page_url`, `subcategory`, `version`, `last_error`, `download_status` (`not_downloaded | queued | downloading | verifying | downloaded | account_required | failed`).
- **Settings fields**: `auto_download_verified`, `virustotal_api_key` (send `""` to clear, never `null`), `check_interval_hours`, `download_dir`, `max_concurrent_downloads`.
- **SSE Event `type`s**: `download_progress`, `download_completed`, `download_failed`, `discovery_scan`, `export_updated`, `heartbeat`.
- **Discoveries**: query `/api/discoveries?status=pending` for the approval tab; fields `source_feed`, `vendor`, `category_guess`, `summary`.

## 4. Mandatory Verification Commands
Run from the project root after any change:
- **Backend & Security Tests**:
  ```powershell
  .\.venv\Scripts\pytest -v
  ```
- **Frontend JS Syntax Check**:
  ```powershell
  node --check frontend/app.js
  ```
- **macOS Shell Script Line Endings**: Ensure `scripts/*.sh` use LF (`\n`), never CRLF.
