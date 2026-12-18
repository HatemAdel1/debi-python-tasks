"""LeetCode 217 - Contains Duplicate (Easy)

Given an integer array ``nums``, return True if any value appears at least
twice in the array, and False if every element is distinct.

Approach: Compare array length against a hash set (early exit via set).
Time Complexity: O(n)
Space Complexity: O(n)
"""

from __future__ import annotations


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen: set[int] = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
