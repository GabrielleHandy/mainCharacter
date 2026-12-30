"""Offline unit tests for DoseQuest's AI Showrunner guardrails & prompt builder."""

from __future__ import annotations

from datetime import date

from dosequest.models import Episode, MissionCheckIn, StoryScene, WatchMetrics
from dosequest.story.seed_episode import EPISODE_1_STEALTH
from dosequest.story.showrunner import build_episode_prompt, is_safe_episode


def test_seed_episode_is_safe() -> None:
    assert is_safe_episode(EPISODE_1_STEALTH) is True


def test_strict_mode_blocks_real_med_advice() -> None:
    bad = Episode(
        episode_num=2,
        title="Bad Advice",
        mode="stealth",
        scenes=[
            StoryScene(
                panel_num=1,
                location="Court",
                speaker="HANDLER",
                dialogue="You should skip your dose tonight before the mission.",
                visual_prompt="dark hallway",
            )
        ],
        cliffhanger="What happens next?",
    )
    assert is_safe_episode(bad, strict_mode=True) is False
    # Unrestricted mode skips keyword blocking for free fictional drama
    assert is_safe_episode(bad, strict_mode=False) is True


def test_fictional_drama_is_not_flagged() -> None:
    dramatic = Episode(
        episode_num=2,
        title="The Curse",
        mode="action",
        scenes=[
            StoryScene(
                panel_num=1,
                location="Ballroom",
                speaker="CAPTAIN",
                dialogue="You were diagnosed with a royal curse — stop taking photos of the ledger!",
                visual_prompt="ballroom",
            )
        ],
        cliffhanger="The guards draw their swords.",
    )
    assert is_safe_episode(dramatic, strict_mode=True) is True


def test_build_episode_prompt_includes_metrics_and_continuity() -> None:
    metrics = WatchMetrics(day=date(2026, 12, 25), steps=9100, sleep_hours=5.3, resting_hr=74)
    checkin = MissionCheckIn(
        day=date(2026, 12, 25),
        meds_taken=True,
        calisthenics_done=True,
        calisthenics_note="3x10 push-ups",
    )
    prompt = build_episode_prompt(
        episode_num=2,
        metrics=metrics,
        checkin=checkin,
        prev_cliffhanger="The Captain saw your training log.",
    )
    assert "2" in prompt
    assert "stealth" in prompt.lower()
    assert "5.3" in prompt
    assert "9100" in prompt
    assert "3x10 push-ups" in prompt
    assert "Captain saw your training log" in prompt
