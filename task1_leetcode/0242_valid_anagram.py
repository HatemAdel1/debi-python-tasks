"""LeetCode 242 - Valid Anagram (Easy)

Given two strings ``s`` and ``t``, return True if ``t`` is an anagram of ``s``.

Approach: Character frequency comparison using ``collections.Counter``.
Time Complexity: O(n)
Space Complexity: O(k), where k is the number of unique characters
"""

from __future__ import annotations

from collections import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return Counter(s) == Counter(t)
