"""Hands-on LeetCode pattern drills (Recognize -> Implement -> Test with pytest)."""

from __future__ import annotations


# 1. Hash Map (Solved!)
def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for i, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], i]
        seen[num] = i
    return []


# 2. Hash Set (Solved!)
def contains_duplicate(nums: list[int]) -> bool:
    seen: set[int] = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


# 3. Stack (Your Turn!)
# Given s = "({[]})", return True if every bracket closes in the right order.
# Hint:
#   - If `ch` is NOT in `pairs`, it's an opening bracket -> `stack.append(ch)`.
#   - Else it's a closing bracket -> if `not stack` or `stack.pop() != pairs[ch]`: return False.
#   - At the end, return `len(stack) == 0`.
def is_valid(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    # TODO: implement!
    raise NotImplementedError("Drill 3 TODO: implement is_valid")


# 4. Sliding Window / Running Min (Bonus Drill!)
# Best Time to Buy & Sell Stock: given daily prices [7, 1, 5, 3, 6, 4],
# return the max profit from buying once and selling later (here 6 - 1 = 5; 0 if none).
# Hint: track `min_price = float("inf")` and `best = 0` as you loop `for price in prices:`.
def max_profit(prices: list[int]) -> int:
    # TODO: implement!
    raise NotImplementedError("Drill 4 TODO: implement max_profit")
