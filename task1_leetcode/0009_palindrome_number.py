"""LeetCode 9 - Palindrome Number (Easy)

Given an integer ``x``, return True if ``x`` is a palindrome, and False
otherwise.

Approach: Reverse half of the digits without converting to a string.
Time Complexity: O(log10(n))
Space Complexity: O(1)
"""

from __future__ import annotations


class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + (x % 10)
            x //= 10

        return x == reversed_half or x == reversed_half // 10
