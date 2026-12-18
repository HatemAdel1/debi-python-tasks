"""LeetCode 206 - Reverse Linked List (Easy)

Given the head of a singly linked list, reverse the list and return the new
head.

Approach: Iterative pointer reversal.
Time Complexity: O(n)
Space Complexity: O(1)
"""

from __future__ import annotations

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional[ListNode] = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev: Optional[ListNode] = None
        curr = head

        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        return prev
