"""LeetCode 1 - Two Sum (Easy)

Given an array of integers ``nums`` and an integer ``target``, return indices
of the two numbers such that they add up to ``target``.

Approach: One-pass hash map storing value -> index.
Time Complexity: O(n)
Space Complexity: O(n)
"""

from __future__ import annotations


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen: dict[int, int] = {}
        for idx, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], idx]
            seen[num] = idx
        raise ValueError("No two sum solution found.")
