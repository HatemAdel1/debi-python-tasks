"""LeetCode 125 - Valid Palindrome (Easy)

Given a string ``s``, return True if it is a palindrome after converting all
uppercase letters to lowercase and removing all non-alphanumeric characters.

Approach: Two pointers converging from both ends.
Time Complexity: O(n)
Space Complexity: O(1)
"""

from __future__ import annotations


class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1

        return True
