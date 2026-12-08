"""Portable export generator (manifest.json + GUIDA_INSTALLAZIONE_MAC.md)."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from backend.models import PluginRecord


def get_plugin_download_dir(base_dir: Path | str, plugin: PluginRecord) -> Path:
    """Return downloads/{category}/{plugin_id} directory path."""
    return Path(base_dir) / plugin.category / plugin.id


def export_manifest_and_guide(
    base_dir: Path | str, plugins: list[PluginRecord]
) -> tuple[Path, Path]:
    """Regenerate downloads/manifest.json and downloads/GUIDA_INSTALLAZIONE_MAC.md."""
    root = Path(base_dir)
    root.mkdir(parents=True, exist_ok=True)

    now = datetime.now(timezone.utc).isoformat()
    downloaded = [p for p in plugins if p.download_status == "downloaded"]

    manifest_data = {
        "app": "PopPunk AU Studio Manager",
        "target_platform": "macOS Apple Silicon (M1+) Audio Unit (.component)",
        "generated_at": now,
        "total_plugins": len(plugins),
        "downloaded_count": len(downloaded),
        "plugins": [
            {
                "id": p.id,
                "name": p.name,
                "vendor": p.vendor,
                "category": p.category,
                "subcategory": p.subcategory,
                "tier": p.tier,
                "download_status": p.download_status,
                "version": p.version,
                "local_file_path": p.local_file_path,
                "file_size_bytes": p.file_size_bytes,
                "sha256": p.sha256,
                "virustotal_status": p.virustotal_status,
                "au_component_names": p.au_component_names,
                "official_page_url": p.official_page_url,
            }
            for p in plugins
        ],
    }

    manifest_path = root / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest_data, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    lines: list[str] = [
        "# PopPunk AU Studio Manager — Guida Installazione Mac (Apple Silicon M1+)",
        "",
        f"Generato il: `{now}`",
        "",
        "## Come trasferire e installare su Mac",
        "1. Copia l'intera cartella `downloads/` sul tuo Mac (chiavetta USB, AirDrop o SSD esterno).",
        "2. Per ogni plugin scaricato (`.dmg`, `.pkg` o `.zip`), segui le istruzioni qui sotto.",
        "3. I file Audio Unit vanno in `/Library/Audio/Plug-Ins/Components/` (o `~/Library/Audio/Plug-Ins/Components/`).",
        "4. Se macOS mostra un avviso Gatekeeper per plugin open-source: **Impostazioni di Sistema > Privacy e Sicurezza > Consenti comunque**.",
        "5. Apri Logic Pro o Ableton Live e lascia completare la scansione Audio Unit.",
        "",
        f"## Plugin Scaricati ({len(downloaded)}/{len(plugins)})",
        "",
    ]

    by_cat: dict[str, list[PluginRecord]] = {}
    for p in plugins:
        by_cat.setdefault(p.category, []).append(p)

    for cat in sorted(by_cat.keys()):
        lines.append(f"### Categoria: `{cat}`")
        lines.append("")
        for p in by_cat[cat]:
            status_badge = "✅ Scaricato" if p.download_status == "downloaded" else (
                "🌐 Portale Ufficiale (Tier B)" if p.tier == "account" else f"⏳ {p.download_status}"
            )
            lines.append(f"#### {p.name} ({p.vendor}) — {status_badge}")
            if p.local_file_path:
                lines.append(f"- **File locale**: `{p.local_file_path}`")
            if p.sha256:
                lines.append(f"- **SHA-256**: `{p.sha256}`")
            if p.au_component_names:
                lines.append(f"- **AU Components**: `{', '.join(p.au_component_names)}`")
            lines.append(f"- **Pagina ufficiale**: {p.official_page_url}")
            lines.append("")
            lines.append("**Installazione macOS:**")
            lines.append(p.install_guide_mac)
            lines.append("")
            lines.append("**Uso Pop-Punk / Easycore:**")
            lines.append(p.poppunk_usage_guide)
            lines.append("")
            lines.append("---")
            lines.append("")

    guide_path = root / "GUIDA_INSTALLAZIONE_MAC.md"
    guide_path.write_text("\n".join(lines), encoding="utf-8")

    return manifest_path, guide_path
