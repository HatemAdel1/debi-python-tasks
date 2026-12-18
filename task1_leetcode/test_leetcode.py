"""Automated unit tests for all 10 LeetCode solutions."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any

import pytest

HERE = Path(__file__).parent


def _load(filename: str) -> Any:
    path = HERE / filename
    spec = importlib.util.spec_from_file_location(path.stem, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _build_list(node_cls: Any, values: list[int]) -> Any:
    dummy = node_cls()
    curr = dummy
    for val in values:
        curr.next = node_cls(val)
        curr = curr.next
    return dummy.next


def _to_list(head: Any) -> list[int]:
    result: list[int] = []
    while head is not None:
        result.append(head.val)
        head = head.next
    return result


def test_two_sum() -> None:
    sol = _load("0001_two_sum.py").Solution()
    assert sol.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert sol.twoSum([3, 2, 4], 6) == [1, 2]
    assert sol.twoSum([3, 3], 6) == [0, 1]
    with pytest.raises(ValueError):
        sol.twoSum([1, 2, 3], 99)


def test_longest_substring() -> None:
    sol = _load("0003_longest_substring.py").Solution()
    assert sol.lengthOfLongestSubstring("abcabcbb") == 3
    assert sol.lengthOfLongestSubstring("bbbbb") == 1
    assert sol.lengthOfLongestSubstring("pwwkew") == 3
    assert sol.lengthOfLongestSubstring("") == 0
    assert sol.lengthOfLongestSubstring("dvdf") == 3


def test_valid_parentheses() -> None:
    sol = _load("0020_valid_parentheses.py").Solution()
    assert sol.isValid("()") is True
    assert sol.isValid("()[]{}") is True
    assert sol.isValid("(]") is False
    assert sol.isValid("([])") is True
    assert sol.isValid("]") is False
    assert sol.isValid("") is True


def test_merge_two_sorted_lists() -> None:
    mod = _load("0021_merge_two_sorted_lists.py")
    sol = mod.Solution()
    merged = sol.mergeTwoLists(
        _build_list(mod.ListNode, [1, 2, 4]),
        _build_list(mod.ListNode, [1, 3, 4]),
    )
    assert _to_list(merged) == [1, 1, 2, 3, 4, 4]
    assert _to_list(sol.mergeTwoLists(None, None)) == []
    assert _to_list(sol.mergeTwoLists(None, _build_list(mod.ListNode, [0]))) == [0]


def test_max_subarray() -> None:
    sol = _load("0053_maximum_subarray.py").Solution()
    assert sol.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert sol.maxSubArray([1]) == 1
    assert sol.maxSubArray([5, 4, -1, 7, 8]) == 23
    assert sol.maxSubArray([-5, -2, -8]) == -2
    with pytest.raises(ValueError):
        sol.maxSubArray([])


def test_max_profit() -> None:
    sol = _load("0121_best_time_to_buy_and_sell_stock.py").Solution()
    assert sol.maxProfit([7, 1, 5, 3, 6, 4]) == 5
    assert sol.maxProfit([7, 6, 4, 3, 1]) == 0
    assert sol.maxProfit([]) == 0
    assert sol.maxProfit([2, 4, 1]) == 2


def test_valid_palindrome() -> None:
    sol = _load("0125_valid_palindrome.py").Solution()
    assert sol.isPalindrome("A man, a plan, a canal: Panama") is True
    assert sol.isPalindrome("race a car") is False
    assert sol.isPalindrome(" ") is True
    assert sol.isPalindrome("0P") is False


def test_reverse_linked_list() -> None:
    mod = _load("0206_reverse_linked_list.py")
    sol = mod.Solution()
    assert _to_list(sol.reverseList(_build_list(mod.ListNode, [1, 2, 3, 4, 5]))) == [
        5,
        4,
        3,
        2,
        1,
    ]
    assert _to_list(sol.reverseList(_build_list(mod.ListNode, [1, 2]))) == [2, 1]
    assert _to_list(sol.reverseList(None)) is not None
    assert _to_list(sol.reverseList(None)) == []


def test_contains_duplicate() -> None:
    sol = _load("0217_contains_duplicate.py").Solution()
    assert sol.containsDuplicate([1, 2, 3, 1]) is True
    assert sol.containsDuplicate([1, 2, 3, 4]) is False
    assert sol.containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
    assert sol.containsDuplicate([]) is False


def test_valid_anagram() -> None:
    sol = _load("0242_valid_anagram.py").Solution()
    assert sol.isAnagram("anagram", "nagaram") is True
    assert sol.isAnagram("rat", "car") is False
    assert sol.isAnagram("a", "ab") is False
    assert sol.isAnagram("", "") is True
