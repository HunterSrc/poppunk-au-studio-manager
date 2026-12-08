"""APScheduler background job manager for periodic freeware feed discovery."""

from __future__ import annotations

from typing import Optional

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger

from backend import database, discovery

_JOB_ID = "discovery_feed_scan"
_scheduler: Optional[AsyncIOScheduler] = None


def _get_scheduler() -> AsyncIOScheduler:
    global _scheduler
    if _scheduler is None:
        _scheduler = AsyncIOScheduler()
    return _scheduler


async def _scheduled_scan_job() -> None:
    await discovery.scan_feeds()


def start_scheduler() -> None:
    sched = _get_scheduler()
    settings = database.get_settings()
    hours = max(1, int(settings.check_interval_hours))
    if not sched.running:
        sched.add_job(
            _scheduled_scan_job,
            trigger=IntervalTrigger(hours=hours),
            id=_JOB_ID,
            replace_existing=True,
        )
        sched.start()


def reschedule(hours: int) -> None:
    sched = _get_scheduler()
    if sched.running:
        sched.reschedule_job(_JOB_ID, trigger=IntervalTrigger(hours=max(1, int(hours))))


def stop_scheduler() -> None:
    global _scheduler
    if _scheduler is not None and _scheduler.running:
        _scheduler.shutdown(wait=False)
    _scheduler = None


def is_running() -> bool:
    return _scheduler is not None and bool(_scheduler.running)


def get_next_run_iso() -> Optional[str]:
    if _scheduler is None or not _scheduler.running:
        return None
    job = _scheduler.get_job(_JOB_ID)
    if job is None or job.next_run_time is None:
        return None
    return job.next_run_time.isoformat()
