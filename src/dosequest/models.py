"""Core Pydantic schemas for DoseQuest (wearables, missions, vault, and AI episodes)."""

from __future__ import annotations

from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


class WatchMetrics(BaseModel):
    """Normalized daily wearable snapshot (from Gadgetbridge SQLite, CSV, or manual entry)."""

    day: date
    steps: int = Field(ge=0)
    sleep_hours: float = Field(ge=0.0, le=24.0)
    resting_hr: int | None = Field(default=None, ge=30, le=200)
    source: Literal["gadgetbridge", "csv", "manual", "demo"] = "demo"

    @property
    def readiness_mode(self) -> Literal["action", "stealth"]:
        """Low sleep or high resting HR shifts today's episode to stealth/recovery mode."""
        if self.sleep_hours < 6.0:
            return "stealth"
        if self.resting_hr is not None and self.resting_hr >= 82:
            return "stealth"
        return "action"


class MissionCheckIn(BaseModel):
    """Daily med clearance + calisthenics training log."""

    day: date
    meds_taken: bool = False
    calisthenics_done: bool = False
    calisthenics_note: str = ""  # e.g. "3x10 push-ups, 60s plank"


class VaultEntry(BaseModel):
    """A single 'Pay Yourself to Play' purchase redirected to the savings vault."""

    item_id: str
    item_name: str
    amount_usd: float = Field(gt=0.0)
    note: str = ""


class StoryScene(BaseModel):
    """One vertical 9:16 storyboard panel inside an AI short episode."""

    panel_num: int = Field(ge=1)
    location: str
    speaker: str
    dialogue: str
    visual_prompt: str


class Episode(BaseModel):
    """Structured AI-generated vertical spy short episode."""

    episode_num: int = Field(ge=1)
    title: str
    mode: Literal["action", "stealth"]
    scenes: list[StoryScene]
    cliffhanger: str
    next_unlock_cost_usd: float = 1.99
