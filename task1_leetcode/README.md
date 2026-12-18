# Task 1: 10 LeetCode Problems (Python)

Clean Python solutions covering core data structures and algorithms, ready for GitHub / GitLab upload.

| # | Problem | Difficulty | Pattern | Time | Space | File |
|---|---|---|---|---|---|---|
| 1 | Two Sum | Easy | Hash Map | O(n) | O(n) | `0001_two_sum.py` |
| 3 | Longest Substring Without Repeating Characters | Medium | Sliding Window | O(n) | O(min(n, k)) | `0003_longest_substring.py` |
| 20 | Valid Parentheses | Easy | Stack | O(n) | O(n) | `0020_valid_parentheses.py` |
| 21 | Merge Two Sorted Lists | Easy | Linked List | O(n + m) | O(1) | `0021_merge_two_sorted_lists.py` |
| 53 | Maximum Subarray | Medium | Dynamic Programming (Kadane) | O(n) | O(1) | `0053_maximum_subarray.py` |
| 121 | Best Time to Buy and Sell Stock | Easy | Greedy / One Pass | O(n) | O(1) | `0121_best_time_to_buy_and_sell_stock.py` |
| 125 | Valid Palindrome | Easy | Two Pointers | O(n) | O(1) | `0125_valid_palindrome.py` |
| 206 | Reverse Linked List | Easy | Linked List | O(n) | O(1) | `0206_reverse_linked_list.py` |
| 217 | Contains Duplicate | Easy | Hash Set | O(n) | O(n) | `0217_contains_duplicate.py` |
| 242 | Valid Anagram | Easy | Frequency Counter | O(n) | O(k) | `0242_valid_anagram.py` |

## Run Tests

```bash
pytest task1_leetcode/test_leetcode.py -v
```
