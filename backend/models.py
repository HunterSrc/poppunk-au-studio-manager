"""Pydantic data models and enums for PopPunk AU Studio Manager."""

from __future__ import annotations

from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class PluginCategory(str, Enum):
    PRODUZIONE = "01_Produzione"
    MIXAGGIO = "02_Mixaggio"
    AMPSIM = "03_AmpSim_Chitarra_Basso"


class PluginTier(str, Enum):
    DIRECT = "direct"
    ACCOUNT = "account"


class DownloadSourceType(str, Enum):
    GITHUB_RELEASE = "github_release"
    DIRECT_URL = "direct_url"
    ACCOUNT_PORTAL = "account_portal"


class DownloadStatus(str, Enum):
    NOT_DOWNLOADED = "not_downloaded"
    QUEUED = "queued"
    DOWNLOADING = "downloading"
    DOWNLOADED = "downloaded"
    FAILED = "failed"


class VirusTotalStatus(str, Enum):
    NOT_CHECKED = "not_checked"
    CLEAN = "clean"
    FLAGGED = "flagged"
    UNAVAILABLE = "unavailable"


class PluginRecord(BaseModel):
    id: str
    name: str
    vendor: str
    category: str
    subcategory: str
    tier: str
    download_source_type: str
    download_url: str
    github_repo: Optional[str] = None
    github_asset_pattern: Optional[str] = None
    official_page_url: str
    docs_url: Optional[str] = None
    au_component_names: list[str] = Field(default_factory=list)
    review_sources: list[str] = Field(default_factory=list)
    apple_silicon_native: bool = True
    license_type: str = "Freeware"
    version: Optional[str] = None
    install_guide_mac: str
    poppunk_usage_guide: str
    tags: list[str] = Field(default_factory=list)
    download_status: str = DownloadStatus.NOT_DOWNLOADED.value
    local_file_path: Optional[str] = None
    file_size_bytes: Optional[int] = None
    sha256: Optional[str] = None
    virustotal_status: str = VirusTotalStatus.NOT_CHECKED.value
    installed_on_mac: bool = False
    last_error: Optional[str] = None
    updated_at: Optional[str] = None


class DiscoveryCandidate(BaseModel):
    id: Optional[int] = None
    title: str
    vendor: str
    source_feed: str
    url: str
    download_url: Optional[str] = None
    summary: str = ""
    category_guess: str = PluginCategory.MIXAGGIO.value
    status: str = "pending"
    discovered_at: str
    reviewed_at: Optional[str] = None
    reason: Optional[str] = None


class AppSettings(BaseModel):
    download_dir: str = "downloads"
    check_interval_hours: int = 24
    auto_download_verified: bool = False
    virustotal_api_key: str = ""
    max_concurrent_downloads: int = 3


class SettingsUpdate(BaseModel):
    download_dir: Optional[str] = None
    check_interval_hours: Optional[int] = Field(default=None, ge=1, le=720)
    auto_download_verified: Optional[bool] = None
    virustotal_api_key: Optional[str] = None
    max_concurrent_downloads: Optional[int] = Field(default=None, ge=1, le=8)


class PlaybookSignalStep(BaseModel):
    step: int
    role: str
    plugin_ids: list[str]
    tip: str


class PlaybookSection(BaseModel):
    id: str
    title: str
    icon: str
    summary: str
    signal_chain: list[PlaybookSignalStep]


class PlaybookResponse(BaseModel):
    title: str
    references: list[str]
    sections: list[PlaybookSection]
