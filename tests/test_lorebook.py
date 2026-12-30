"""Offline unit tests for DoseQuest's keyword-triggered Lorebook."""

from __future__ import annotations

from dosequest.story.lorebook import SEASON_1_LORE, LoreEntry, select_lore


def test_selects_only_triggered_entries_case_insensitive() -> None:
    hits = select_lore("The CAPTAIN spotted my Midnight Cloak in the hallway.")
    ids = [e.id for e in hits]
    assert "captain" in ids
    assert "midnight_cloak" in ids
    assert "exile" not in ids


def test_sorts_by_priority_descending() -> None:
    hits = select_lore("cloak and elixir and captain")
    assert [e.id for e in hits] == ["captain", "elixir", "midnight_cloak"]


def test_respects_max_chars_context_budget() -> None:
    tiny_entries = [
        LoreEntry(id="low", title="Low", keywords=["hero"], content="x" * 60, priority=1),
        LoreEntry(id="high", title="High", keywords=["hero"], content="y" * 60, priority=10),
        LoreEntry(id="mid", title="Mid", keywords=["hero"], content="z" * 60, priority=5),
    ]
    hits = select_lore("hero", entries=tiny_entries, max_chars=130)
    # Only 2 entries fit (60 + 60 = 120 <= 130), and highest priority wins!
    assert [e.id for e in hits] == ["high", "mid"]
