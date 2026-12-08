---
name: macos-au-logic-compatibility
description: >-
  Use this skill when checking whether an audio plugin works natively on Mac M1
  (Apple Silicon) with Logic Pro 12/13, verifying Audio Unit (.component / AUv3)
  installation paths, troubleshooting auval validation, or maintaining
  backend/macos_bridge.py.
---

# macOS Apple Silicon & Logic Pro Audio Unit Compatibility

This skill enforces strict compatibility rules for the target studio workstation: **Mac M1 (Apple Silicon `arm64`) running Logic Pro 12/13**.

## Non-Negotiable Format Rules
1. **Audio Units (AU) ONLY**: Logic Pro does **not** load VST or VST3 plugins natively. Never classify a VST-only or Windows-only plugin as compatible.
   - **AUv2**: Packaged as `.component` bundles.
   - **AUv3**: App extensions bundled inside a macOS `.app` in `/Applications/` (must be launched once to self-register with `AudioComponentRegistrar`).
2. **Apple Silicon (`arm64` / Universal 2)**: Prefer native Apple Silicon or Universal 2 builds. Legacy Intel-only (`x86_64`) plugins require running Logic Pro under Rosetta 2 and should be avoided (e.g., skip legacy macOS ports like GVST GClip).
3. **Cross-Platform Collector Rule**: This app runs on both Windows and macOS, but downloaded installers MUST remain **exclusively macOS AU** (`.dmg`, `.pkg`, or macOS `.zip`).

## Verified macOS System Paths
`backend/macos_bridge.py` scans these exact directories to detect installed AUv2 plugins:
- **System-wide (most installers)**: `/Library/Audio/Plug-Ins/Components/`
- **User-specific**: `~/Library/Audio/Plug-Ins/Components/`
- **AUv3 host apps**: `/Applications/`

## Verified Logic Pro & `auval` Diagnostics (macOS Terminal)
Include or run these verified commands when helping the user troubleshoot missing or failed plugins on Mac M1:

1. **List all registered Audio Units**:
   ```bash
   auval -a
   ```
2. **Validate a specific AU plugin manually**:
   ```bash
   auval -v <type> <subtype> <manufacturer>
   ```
   *(For legacy Intel-only testing under Rosetta 2: `arch -x86_64 auval -v <type> <subtype> <manufacturer>`)*
3. **Reset stale Audio Unit cache** (quit Logic Pro first):
   ```bash
   rm ~/Library/Caches/AudioUnitCache/com.apple.audiounits.cache
   rm ~/Library/Caches/AudioUnitCache/com.apple.audio.InfoCache
   ```
   *(Also verify in **Logic Pro > Settings > Plug-in Manager**; on Apple Silicon, Logic isolates third-party AUs in separate memory spaces so a failing plugin won't crash the DAW).*

## Checklist for `catalog_seed.py` & `macos_bridge.py`
- Always populate `au_component_names` with the real `.component` bundle name(s) (e.g., `["TDR Nova.component"]`) so macOS auto-detection matches cleanly.
- When selecting GitHub Release assets in `backend/downloader.py`, match macOS/OSX/Universal/ARM64 `.dmg`/`.pkg`/`.zip` assets and explicitly exclude Linux, Windows, `.exe`, `.msi`, and source tarballs.
