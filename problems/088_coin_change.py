"""
Problem: Coin Change (LeetCode #322)
Difficulty: Medium
Topic: Dynamic Programming (Unbounded Knapsack)

Return the fewest number of coins needed to make up `amount`, or `-1` if impossible.

Approach:
Bottom-up DP where `dp[a]` is the minimum coins needed to form amount `a`.

Time Complexity: O(amount * len(coins))
Space Complexity: O(amount)
"""

from typing import List


def coin_change(coins: List[int], amount: int) -> int:
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0

    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] <= amount else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    print("All test cases passed!")
