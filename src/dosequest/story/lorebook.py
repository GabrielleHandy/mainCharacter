"""Keyword-triggered Lorebook (context-budgeted RAG), inspired by OOC & Isekai Zero.

Instead of stuffing the entire world bible into every prompt, only entries whose
keywords appear in the current scene / OOC note / equipped items get injected —
respecting a strict character budget (`max_chars`) sorted by `priority`.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class LoreEntry(BaseModel):
    """One triggerable world-building entry inside the Lorebook."""

    id: str
    title: str
    keywords: list[str]
    content: str
    priority: int = Field(default=1, ge=1, le=10)  # higher = injected first


SEASON_1_LORE: list[LoreEntry] = [
    LoreEntry(
        id="captain",
        title="Royal Captain Voss",
        keywords=["captain", "voss", "sword", "guard"],
        content="Captain Voss leads the Conservatory Guard. Sharp, suspicious of sudden changes, secretly loyal to the late queen.",
        priority=9,
    ),
    LoreEntry(
        id="elixir",
        title="Soul-Anchor Elixir",
        keywords=["elixir", "anchor", "meds", "vial"],
        content="Daily soul-anchor elixirs keep the transmigrated protagonist tethered to the noble host's body.",
        priority=8,
    ),
    LoreEntry(
        id="exile",
        title="Chapter 5 Exile Plot",
        keywords=["exile", "chapter 5", "trial", "banish"],
        content="In the original novel, the forgotten side-character is framed for treason and exiled from the capital in Chapter 5.",
        priority=7,
    ),
    LoreEntry(
        id="midnight_cloak",
        title="Midnight Cloak",
        keywords=["midnight cloak", "cloak", "cape"],
        content="Woven with shadow-thread from the apothecary market; softens footsteps during moonlit recon scenes.",
        priority=5,
    ),
]


# ----------------------------------------------------------------------
# Week 2 Lesson 1 TODO: Context-Budgeted Lorebook Selector
#   1. Lowercase `text` once (`lower_text = text.lower()`).
#   2. Keep only entries where ANY keyword (lowercased) is in `lower_text`.
#   3. Sort matching entries by `entry.priority` DESCENDING (`reverse=True`).
#   4. Loop through sorted matches, tracking `used = 0`:
#      - If `used + len(entry.content) <= max_chars`:
#          append `entry` to `selected` and add `len(entry.content)` to `used`.
#   5. Return `selected`.
# ----------------------------------------------------------------------
def select_lore(
    text: str,
    entries: list[LoreEntry] = SEASON_1_LORE,
    max_chars: int = 400,
) -> list[LoreEntry]:
    raise NotImplementedError("TODO: implement select_lore")
