"""Offline unit tests for the Code Trials spaced-repetition mini-game."""

from __future__ import annotations

from pathlib import Path

from dosequest.games.code_trials import CodeTrialsEngine


def test_correct_answer_awards_guild_points_and_updates_stats(tmp_path: Path) -> None:
    engine = CodeTrialsEngine(tmp_path / "trials.db")
    assert engine.get_points() == 0

    res = engine.submit_answer("two_sum", 0)
    assert res["ok"] is True
    assert res["correct"] is True
    assert res["earned"] == 15
    assert res["total_points"] == 15
    assert engine.get_points() == 15
    assert engine.get_topic_stats()["hash_map"] == {"attempts": 1, "correct": 1}


def test_wrong_answer_gives_zero_points_and_tracks_miss(tmp_path: Path) -> None:
    engine = CodeTrialsEngine(tmp_path / "trials.db")

    res = engine.submit_answer("two_sum", 2)
    assert res["correct"] is False
    assert res["earned"] == 0
    assert engine.get_points() == 0
    assert engine.get_topic_stats()["hash_map"] == {"attempts": 1, "correct": 0}


def test_next_question_excludes_previous(tmp_path: Path) -> None:
    engine = CodeTrialsEngine(tmp_path / "trials.db")
    q = engine.next_question(exclude_id="two_sum")
    assert q.id != "two_sum"
