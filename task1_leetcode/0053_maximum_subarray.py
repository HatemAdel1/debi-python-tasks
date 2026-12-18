"""LeetCode 53 - Maximum Subarray (Medium)

Given an integer array ``nums``, find the contiguous subarray with the largest
sum and return its sum.

Approach: Kadane's algorithm (dynamic programming in constant space).
Time Complexity: O(n)
Space Complexity: O(1)
"""

from __future__ import annotations


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        if not nums:
            raise ValueError("Input array must not be empty.")

        current_sum = nums[0]
        best_sum = nums[0]

        for num in nums[1:]:
            current_sum = max(num, current_sum + num)
            best_sum = max(best_sum, current_sum)

        return best_sum
