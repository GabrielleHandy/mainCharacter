"""Wearable metrics adapter for Gadgetbridge SQLite exports (+ demo fallback).

Gadgetbridge stores Amazfit data locally in SQLite with zero cloud account!
Common tables:
  - BASE_ACTIVITY_SUMMARY / MI_BAND_ACTIVITY_SAMPLE (timestamp, steps, heart_rate)
"""

from __future__ import annotations

import sqlite3
from datetime import date
from pathlib import Path

from dosequest.models import WatchMetrics


def load_demo_metrics(day: date | None = None) -> WatchMetrics:
    """Offline demo snapshot so the app & tests work before connecting a watch export."""
    return WatchMetrics(
        day=day or date.today(),
        steps=7420,
        sleep_hours=5.4,
        resting_hr=72,
        source="demo",
    )


# ----------------------------------------------------------------------
# Lesson 1 TODO: Read a daily WatchMetrics row from a local SQLite table
#   For our MVP, assume a clean `daily_metrics(day, steps, sleep_hours, resting_hr)`
#   table (we'll add a raw Gadgetbridge mapper right after!).
#   1. If `not db_path.exists()`, return `None`.
#   2. Open `sqlite3.connect(db_path)` using a context manager (`with sqlite3.connect(...) as conn:`).
#   3. Query:
#        SELECT day, steps, sleep_hours, resting_hr
#        FROM daily_metrics WHERE day = ?
#      with `(target_day.isoformat(),)` as the parameter (NEVER f-strings — SQL injection!).
#   4. Fetch one row with `cur.fetchone()`. If `row is None`, return `None`.
#   5. Return `WatchMetrics(day=date.fromisoformat(row[0]), steps=row[1],
#        sleep_hours=row[2], resting_hr=row[3], source="gadgetbridge")`.
# ----------------------------------------------------------------------
def load_metrics_from_sqlite(db_path: Path, target_day: date) -> WatchMetrics | None:
    if not db_path.exists():
        return None
    with sqlite3.connect(db_path) as conn:
        cur = conn.execute("SELECT day, steps, sleep_hours, resting_hr FROM daily_metrics WHERE day = ?",(target_day.isoformat(),) )
        metrics = cur.fetchone()
        if metrics is None:
            return None

        return WatchMetrics(day=date.fromisoformat(metrics[0]), steps=metrics[1],
        sleep_hours=metrics[2], resting_hr=metrics[3], source="gadgetbridge")