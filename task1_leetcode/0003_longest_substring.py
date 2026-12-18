"""LeetCode 3 - Longest Substring Without Repeating Characters (Medium)

Given a string ``s``, find the length of the longest substring without
repeating characters.

Approach: Sliding window with hash map tracking each character's last index.
Time Complexity: O(n)
Space Complexity: O(min(n, alphabet))
"""

from __future__ import annotations


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen: dict[str, int] = {}
        left = 0
        best = 0

        for right, ch in enumerate(s):
            if ch in last_seen and last_seen[ch] >= left:
                left = last_seen[ch] + 1
            last_seen[ch] = right
            best = max(best, right - left + 1)

        return best
