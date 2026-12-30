"""Offline unit tests for Gadgetbridge SQLite wearable reader."""

from __future__ import annotations

import sqlite3
from datetime import date
from pathlib import Path

from dosequest.wearables.gadgetbridge import load_metrics_from_sqlite


def _seed_db(path: Path) -> None:
    with sqlite3.connect(path) as conn:
        conn.execute(
            """
            CREATE TABLE daily_metrics (
                day TEXT PRIMARY KEY,
                steps INTEGER NOT NULL,
                sleep_hours REAL NOT NULL,
                resting_hr INTEGER
            )
            """
        )
        conn.execute(
            "INSERT INTO daily_metrics VALUES (?, ?, ?, ?)",
            ("2026-12-24", 8420, 5.2, 74),
        )
        conn.execute(
            "INSERT INTO daily_metrics VALUES (?, ?, ?, ?)",
            ("2026-12-25", 10200, 7.6, 62),
        )


def test_missing_db_returns_none(tmp_path: Path) -> None:
    assert load_metrics_from_sqlite(tmp_path / "nope.db", date(2026, 12, 24)) is None


def test_missing_day_returns_none(tmp_path: Path) -> None:
    db = tmp_path / "watch.db"
    _seed_db(db)
    assert load_metrics_from_sqlite(db, date(2026, 1, 1)) is None


def test_reads_metrics_and_sets_readiness_mode(tmp_path: Path) -> None:
    db = tmp_path / "watch.db"
    _seed_db(db)

    tired = load_metrics_from_sqlite(db, date(2026, 12, 24))
    assert tired is not None
    assert tired.steps == 8420
    assert tired.source == "gadgetbridge"
    assert tired.readiness_mode == "stealth"  # 5.2h sleep < 6.0h!

    rested = load_metrics_from_sqlite(db, date(2026, 12, 25))
    assert rested is not None
    assert rested.readiness_mode == "action"
