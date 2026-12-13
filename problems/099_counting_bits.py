"""
Problem: Counting Bits (LeetCode #338)
Difficulty: Easy
Topic: Bit Manipulation, Dynamic Programming

Given integer `n`, return an array `ans` of length `n + 1` where `ans[i]` is the
number of 1-bits in the binary representation of `i`.

Approach:
Use the recurrence `dp[i] = dp[i >> 1] + (i & 1)` to compute all counts in O(n).

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List


def count_bits(n: int) -> List[int]:
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp


if __name__ == "__main__":
    assert count_bits(2) == [0, 1, 1]
    assert count_bits(5) == [0, 1, 1, 2, 1, 2]
    print("All test cases passed!")
