"""
Problem: Best Time to Buy and Sell Stock (LeetCode #121)
Difficulty: Easy
Topic: Sliding Window, Greedy

Find the maximum profit achievable from one buy and one subsequent sell.

Approach:
Track the lowest price seen so far and update the maximum profit at each day.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def max_profit(prices: List[int]) -> int:
    min_price = float("inf")
    best = 0
    for price in prices:
        if price < min_price:
            min_price = price
        else:
            best = max(best, price - min_price)
    return int(best)


if __name__ == "__main__":
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0
    print("All test cases passed!")
