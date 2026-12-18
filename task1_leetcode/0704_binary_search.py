"""LeetCode 704 - Binary Search (Easy)

Given a sorted array of distinct integers ``nums`` and a target value
``target``, return the index if found; otherwise return -1.

Approach: Classic iterative binary search.
Time Complexity: O(log n)
Space Complexity: O(1)
"""

from __future__ import annotations


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1
