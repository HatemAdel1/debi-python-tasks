"""LeetCode 121 - Best Time to Buy and Sell Stock (Easy)

Given an array ``prices`` where ``prices[i]`` is the price of a stock on day
``i``, return the maximum profit from one buy and one later sell.

Approach: Single pass tracking the minimum price seen so far.
Time Complexity: O(n)
Space Complexity: O(1)
"""

from __future__ import annotations


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = float("inf")
        best_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price
            else:
                best_profit = max(best_profit, int(price - min_price))

        return best_profit
