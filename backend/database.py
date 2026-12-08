"""SQLite persistence layer for PopPunk AU Studio Manager."""

from __future__ import annotations

import json
import os
import sqlite3
import threading
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator, Optional

from backend.models import AppSettings, DiscoveryCandidate, PluginRecord, SettingsUpdate

_DEFAULT_DB_PATH = Path("data") / "poppunk_studio.db"
_DB_LOCK = threading.RLock()
_ACTIVE_DB_PATH: Path = Path(os.environ.get("POPPUNK_DB_PATH", str(_DEFAULT_DB_PATH)))


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def set_db_path(db_path: Path | str) -> None:
    global _ACTIVE_DB_PATH
    _ACTIVE_DB_PATH = Path(db_path)


def get_db_path() -> Path:
    return _ACTIVE_DB_PATH


@contextmanager
def _connect() -> Iterator[sqlite3.Connection]:
    _ACTIVE_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(_ACTIVE_DB_PATH), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA foreign_keys=ON;")
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db(db_path: Optional[Path | str] = None) -> None:
    """Create SQLite tables if they do not exist."""
    if db_path is not None:
        set_db_path(db_path)

    with _DB_LOCK:
        with _connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS plugins (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    vendor TEXT NOT NULL,
                    category TEXT NOT NULL,
                    subcategory TEXT NOT NULL,
                    tier TEXT NOT NULL,
                    download_source_type TEXT NOT NULL,
                    download_url TEXT NOT NULL,
                    github_repo TEXT,
                    github_asset_pattern TEXT,
                    official_page_url TEXT NOT NULL,
                    docs_url TEXT,
                    au_component_names TEXT NOT NULL DEFAULT '[]',
                    review_sources TEXT NOT NULL DEFAULT '[]',
                    apple_silicon_native INTEGER NOT NULL DEFAULT 1,
                    license_type TEXT NOT NULL DEFAULT 'Freeware',
                    version TEXT,
                    install_guide_mac TEXT NOT NULL,
                    poppunk_usage_guide TEXT NOT NULL,
                    tags TEXT NOT NULL DEFAULT '[]',
                    download_status TEXT NOT NULL DEFAULT 'not_downloaded',
                    local_file_path TEXT,
                    file_size_bytes INTEGER,
                    sha256 TEXT,
                    virustotal_status TEXT NOT NULL DEFAULT 'not_checked',
                    installed_on_mac INTEGER NOT NULL DEFAULT 0,
                    last_error TEXT,
                    updated_at TEXT
                );

                CREATE TABLE IF NOT EXISTS discoveries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    vendor TEXT NOT NULL,
                    source_feed TEXT NOT NULL,
                    url TEXT NOT NULL UNIQUE,
                    download_url TEXT,
                    summary TEXT NOT NULL DEFAULT '',
                    category_guess TEXT NOT NULL DEFAULT '02_Mixaggio',
                    status TEXT NOT NULL DEFAULT 'pending',
                    discovered_at TEXT NOT NULL,
                    reviewed_at TEXT,
                    reason TEXT
                );

                CREATE TABLE IF NOT EXISTS settings (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                );
                """
            )
            # Ensure default settings exist
            defaults = AppSettings().model_dump()
            for k, v in defaults.items():
                conn.execute(
                    "INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)",
                    (k, json.dumps(v)),
                )
            conn.commit()


def _row_to_plugin(row: sqlite3.Row) -> PluginRecord:
    return PluginRecord(
        id=row["id"],
        name=row["name"],
        vendor=row["vendor"],
        category=row["category"],
        subcategory=row["subcategory"],
        tier=row["tier"],
        download_source_type=row["download_source_type"],
        download_url=row["download_url"],
        github_repo=row["github_repo"],
        github_asset_pattern=row["github_asset_pattern"],
        official_page_url=row["official_page_url"],
        docs_url=row["docs_url"],
        au_component_names=json.loads(row["au_component_names"] or "[]"),
        review_sources=json.loads(row["review_sources"] or "[]"),
        apple_silicon_native=bool(row["apple_silicon_native"]),
        license_type=row["license_type"],
        version=row["version"],
        install_guide_mac=row["install_guide_mac"],
        poppunk_usage_guide=row["poppunk_usage_guide"],
        tags=json.loads(row["tags"] or "[]"),
        download_status=row["download_status"],
        local_file_path=row["local_file_path"],
        file_size_bytes=row["file_size_bytes"],
        sha256=row["sha256"],
        virustotal_status=row["virustotal_status"],
        installed_on_mac=bool(row["installed_on_mac"]),
        last_error=row["last_error"],
        updated_at=row["updated_at"],
    )


def _row_to_discovery(row: sqlite3.Row) -> DiscoveryCandidate:
    return DiscoveryCandidate(
        id=row["id"],
        title=row["title"],
        vendor=row["vendor"],
        source_feed=row["source_feed"],
        url=row["url"],
        download_url=row["download_url"],
        summary=row["summary"],
        category_guess=row["category_guess"],
        status=row["status"],
        discovered_at=row["discovered_at"],
        reviewed_at=row["reviewed_at"],
        reason=row["reason"],
    )


def seed_catalog(plugins: list[PluginRecord]) -> None:
    """Insert new catalog plugins and refresh metadata without clobbering user state."""
    now = utc_now_iso()
    with _DB_LOCK:
        with _connect() as conn:
            for p in plugins:
                existing = conn.execute(
                    "SELECT id FROM plugins WHERE id = ?", (p.id,)
                ).fetchone()
                if existing is None:
                    conn.execute(
                        """
                        INSERT INTO plugins (
                            id, name, vendor, category, subcategory, tier,
                            download_source_type, download_url, github_repo, github_asset_pattern,
                            official_page_url, docs_url, au_component_names, review_sources,
                            apple_silicon_native, license_type, version,
                            install_guide_mac, poppunk_usage_guide, tags,
                            download_status, local_file_path, file_size_bytes, sha256,
                            virustotal_status, installed_on_mac, last_error, updated_at
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            p.id,
                            p.name,
                            p.vendor,
                            p.category,
                            p.subcategory,
                            p.tier,
                            p.download_source_type,
                            p.download_url,
                            p.github_repo,
                            p.github_asset_pattern,
                            p.official_page_url,
                            p.docs_url,
                            json.dumps(p.au_component_names),
                            json.dumps(p.review_sources),
                            int(p.apple_silicon_native),
                            p.license_type,
                            p.version,
                            p.install_guide_mac,
                            p.poppunk_usage_guide,
                            json.dumps(p.tags),
                            p.download_status,
                            p.local_file_path,
                            p.file_size_bytes,
                            p.sha256,
                            p.virustotal_status,
                            int(p.installed_on_mac),
                            p.last_error,
                            p.updated_at or now,
                        ),
                    )
                else:
                    conn.execute(
                        """
                        UPDATE plugins SET
                            name = ?, vendor = ?, category = ?, subcategory = ?,
                            tier = ?, download_source_type = ?, download_url = ?,
                            github_repo = ?, github_asset_pattern = ?,
                            official_page_url = ?, docs_url = ?,
                            au_component_names = ?, review_sources = ?,
                            apple_silicon_native = ?, license_type = ?,
                            install_guide_mac = ?, poppunk_usage_guide = ?,
                            tags = ?
                        WHERE id = ?
                        """,
                        (
                            p.name,
                            p.vendor,
                            p.category,
                            p.subcategory,
                            p.tier,
                            p.download_source_type,
                            p.download_url,
                            p.github_repo,
                            p.github_asset_pattern,
                            p.official_page_url,
                            p.docs_url,
                            json.dumps(p.au_component_names),
                            json.dumps(p.review_sources),
                            int(p.apple_silicon_native),
                            p.license_type,
                            p.install_guide_mac,
                            p.poppunk_usage_guide,
                            json.dumps(p.tags),
                            p.id,
                        ),
                    )
            conn.commit()


def list_plugins(
    category: Optional[str] = None,
    tier: Optional[str] = None,
    status: Optional[str] = None,
    search: Optional[str] = None,
) -> list[PluginRecord]:
    query = "SELECT * FROM plugins WHERE 1=1"
    params: list[Any] = []

    if category and category != "all":
        query += " AND category = ?"
        params.append(category)
    if tier and tier != "all":
        query += " AND tier = ?"
        params.append(tier)
    if status and status != "all":
        if status == "installed":
            query += " AND installed_on_mac = 1"
        else:
            query += " AND download_status = ?"
            params.append(status)
    if search:
        like = f"%{search.strip()}%"
        query += " AND (name LIKE ? OR vendor LIKE ? OR subcategory LIKE ? OR tags LIKE ?)"
        params.extend([like, like, like, like])

    query += " ORDER BY category ASC, tier DESC, name ASC"

    with _DB_LOCK:
        with _connect() as conn:
            rows = conn.execute(query, params).fetchall()
    return [_row_to_plugin(r) for r in rows]


def get_plugin(plugin_id: str) -> Optional[PluginRecord]:
    with _DB_LOCK:
        with _connect() as conn:
            row = conn.execute(
                "SELECT * FROM plugins WHERE id = ?", (plugin_id,)
            ).fetchone()
    return _row_to_plugin(row) if row else None


def upsert_plugin(p: PluginRecord) -> None:
    now = utc_now_iso()
    with _DB_LOCK:
        with _connect() as conn:
            conn.execute(
                """
                INSERT INTO plugins (
                    id, name, vendor, category, subcategory, tier,
                    download_source_type, download_url, github_repo, github_asset_pattern,
                    official_page_url, docs_url, au_component_names, review_sources,
                    apple_silicon_native, license_type, version,
                    install_guide_mac, poppunk_usage_guide, tags,
                    download_status, local_file_path, file_size_bytes, sha256,
                    virustotal_status, installed_on_mac, last_error, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    name=excluded.name, vendor=excluded.vendor, category=excluded.category,
                    subcategory=excluded.subcategory, tier=excluded.tier,
                    download_source_type=excluded.download_source_type, download_url=excluded.download_url,
                    github_repo=excluded.github_repo, github_asset_pattern=excluded.github_asset_pattern,
                    official_page_url=excluded.official_page_url, docs_url=excluded.docs_url,
                    au_component_names=excluded.au_component_names, review_sources=excluded.review_sources,
                    apple_silicon_native=excluded.apple_silicon_native, license_type=excluded.license_type,
                    version=excluded.version, install_guide_mac=excluded.install_guide_mac,
                    poppunk_usage_guide=excluded.poppunk_usage_guide, tags=excluded.tags,
                    download_status=excluded.download_status, local_file_path=excluded.local_file_path,
                    file_size_bytes=excluded.file_size_bytes, sha256=excluded.sha256,
                    virustotal_status=excluded.virustotal_status, installed_on_mac=excluded.installed_on_mac,
                    last_error=excluded.last_error, updated_at=excluded.updated_at
                """,
                (
                    p.id,
                    p.name,
                    p.vendor,
                    p.category,
                    p.subcategory,
                    p.tier,
                    p.download_source_type,
                    p.download_url,
                    p.github_repo,
                    p.github_asset_pattern,
                    p.official_page_url,
                    p.docs_url,
                    json.dumps(p.au_component_names),
                    json.dumps(p.review_sources),
                    int(p.apple_silicon_native),
                    p.license_type,
                    p.version,
                    p.install_guide_mac,
                    p.poppunk_usage_guide,
                    json.dumps(p.tags),
                    p.download_status,
                    p.local_file_path,
                    p.file_size_bytes,
                    p.sha256,
                    p.virustotal_status,
                    int(p.installed_on_mac),
                    p.last_error,
                    p.updated_at or now,
                ),
            )
            conn.commit()


def update_plugin_fields(plugin_id: str, **fields: Any) -> Optional[PluginRecord]:
    if not fields:
        return get_plugin(plugin_id)

    fields["updated_at"] = utc_now_iso()
    assignments: list[str] = []
    values: list[Any] = []
    for k, v in fields.items():
        if k in {"au_component_names", "review_sources", "tags"} and isinstance(v, list):
            v = json.dumps(v)
        elif k in {"apple_silicon_native", "installed_on_mac"}:
            v = int(bool(v))
        assignments.append(f"{k} = ?")
        values.append(v)

    values.append(plugin_id)
    with _DB_LOCK:
        with _connect() as conn:
            conn.execute(
                f"UPDATE plugins SET {', '.join(assignments)} WHERE id = ?",
                values,
            )
            conn.commit()
    return get_plugin(plugin_id)


def add_discovery(candidate: DiscoveryCandidate) -> Optional[int]:
    with _DB_LOCK:
        with _connect() as conn:
            existing = conn.execute(
                "SELECT id FROM discoveries WHERE url = ?", (candidate.url,)
            ).fetchone()
            if existing is not None:
                return None
            cur = conn.execute(
                """
                INSERT INTO discoveries (
                    title, vendor, source_feed, url, download_url, summary,
                    category_guess, status, discovered_at, reviewed_at, reason
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    candidate.title,
                    candidate.vendor,
                    candidate.source_feed,
                    candidate.url,
                    candidate.download_url,
                    candidate.summary,
                    candidate.category_guess,
                    candidate.status,
                    candidate.discovered_at,
                    candidate.reviewed_at,
                    candidate.reason,
                ),
            )
            conn.commit()
            return cur.lastrowid


def list_discoveries(status: Optional[str] = None) -> list[DiscoveryCandidate]:
    query = "SELECT * FROM discoveries"
    params: list[Any] = []
    if status and status != "all":
        query += " WHERE status = ?"
        params.append(status)
    query += " ORDER BY discovered_at DESC, id DESC"
    with _DB_LOCK:
        with _connect() as conn:
            rows = conn.execute(query, params).fetchall()
    return [_row_to_discovery(r) for r in rows]


def get_discovery(discovery_id: int) -> Optional[DiscoveryCandidate]:
    with _DB_LOCK:
        with _connect() as conn:
            row = conn.execute(
                "SELECT * FROM discoveries WHERE id = ?", (discovery_id,)
            ).fetchone()
    return _row_to_discovery(row) if row else None


def update_discovery_status(
    discovery_id: int, status: str, reason: Optional[str] = None
) -> Optional[DiscoveryCandidate]:
    now = utc_now_iso()
    with _DB_LOCK:
        with _connect() as conn:
            conn.execute(
                "UPDATE discoveries SET status = ?, reviewed_at = ?, reason = COALESCE(?, reason) WHERE id = ?",
                (status, now, reason, discovery_id),
            )
            conn.commit()
    return get_discovery(discovery_id)


def get_settings() -> AppSettings:
    with _DB_LOCK:
        with _connect() as conn:
            rows = conn.execute("SELECT key, value FROM settings").fetchall()
    data: dict[str, Any] = {}
    for row in rows:
        try:
            data[row["key"]] = json.loads(row["value"])
        except Exception:
            data[row["key"]] = row["value"]
    return AppSettings(**data)


def update_settings(patch: SettingsUpdate) -> AppSettings:
    updates = patch.model_dump(exclude_none=True)
    if updates:
        with _DB_LOCK:
            with _connect() as conn:
                for k, v in updates.items():
                    conn.execute(
                        "INSERT INTO settings (key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                        (k, json.dumps(v)),
                    )
                conn.commit()
    return get_settings()
