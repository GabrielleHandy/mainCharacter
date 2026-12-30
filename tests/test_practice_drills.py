"""Pytest runner for your hands-on LeetCode practice drills."""

from __future__ import annotations

from dosequest.games.practice_drills import contains_duplicate, is_valid, max_profit, two_sum


def test_two_sum() -> None:
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]


def test_contains_duplicate() -> None:
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False


def test_is_valid() -> None:
    assert is_valid("({[]})") is True
    assert is_valid("()[]{}") is True
    assert is_valid("(]") is False
    assert is_valid("([)]") is False
    assert is_valid("]") is False


def test_max_profit() -> None:
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0
