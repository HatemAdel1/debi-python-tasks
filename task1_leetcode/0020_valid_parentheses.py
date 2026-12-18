"""LeetCode 20 - Valid Parentheses (Easy)

Given a string containing just '(', ')', '{', '}', '[' and ']', determine if
the input string is valid.

Approach: Stack matching closing brackets against the latest opening bracket.
Time Complexity: O(n)
Space Complexity: O(n)
"""

from __future__ import annotations


class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "}": "{", "]": "["}
        stack: list[str] = []

        for ch in s:
            if ch in pairs:
                if not stack or stack.pop() != pairs[ch]:
                    return False
            else:
                stack.append(ch)

        return not stack
