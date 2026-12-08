"""macOS / Windows cross-platform bridge for installer launch and AU scanning."""

from __future__ import annotations

import platform
import subprocess
import sys
from pathlib import Path
from typing import Any, Optional

from backend import database
from backend.models import PluginRecord


def get_platform_info() -> tuple[str, str]:
    """Return (os_platform, os_mode)."""
    sys_name = platform.system().lower() or sys.platform
    if sys.platform == "darwin":
        return sys_name, "macos_native"
    return sys_name, "portable_windows"


def open_installer(local_file_path: Optional[str]) -> tuple[bool, str]:
    """Open the downloaded macOS installer (or reveal it in Explorer on Windows)."""
    if not local_file_path:
        return False, "Nessun file scaricato per questo plugin."

    path = Path(local_file_path)
    if not path.exists():
        return False, f"File non trovato su disco: {path}"

    if sys.platform == "darwin":
        subprocess.Popen(["open", str(path.resolve())])
        return True, f"Installer aperto su macOS: {path.name}"

    if sys.platform.startswith("win"):
        subprocess.Popen(["explorer", "/select,", str(path.resolve())])
        return (
            True,
            f"Cartella aperta in Esplora File ({path.name}). Copia la cartella downloads/ sul Mac M1 per installare.",
        )

    return False, f"Apertura automatica non supportata su {sys.platform}."


def rescan_au_components(plugins: list[PluginRecord]) -> dict[str, Any]:
    """Scan macOS Audio Unit component directories and match against catalog."""
    if sys.platform != "darwin":
        return {
            "scanned": False,
            "found_components": [],
            "matched_plugins": [],
            "message": (
                "Scansione AU (.component) disponibile solo su macOS. "
                "Su Windows puoi segnare manualmente i plugin installati sul tuo Mac."
            ),
        }

    search_dirs = [
        Path("/Library/Audio/Plug-Ins/Components"),
        Path.home() / "Library" / "Audio" / "Plug-Ins" / "Components",
    ]
    found_components: list[str] = []
    for d in search_dirs:
        if d.exists() and d.is_dir():
            for item in d.iterdir():
                if item.name.lower().endswith(".component"):
                    found_components.append(item.name)

    found_lower = {name.lower() for name in found_components}
    matched_plugins: list[str] = []

    for plugin in plugins:
        is_installed = any(
            comp.lower() in found_lower for comp in plugin.au_component_names
        )
        if is_installed:
            matched_plugins.append(plugin.id)
        if is_installed != plugin.installed_on_mac:
            database.update_plugin_fields(plugin.id, installed_on_mac=is_installed)

    return {
        "scanned": True,
        "found_components": sorted(set(found_components)),
        "matched_plugins": matched_plugins,
        "message": f"Trovati {len(found_components)} componenti AU, {len(matched_plugins)} plugin del catalogo rilevati.",
    }
