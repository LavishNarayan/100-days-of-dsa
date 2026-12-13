"""
Problem: House Robber (LeetCode #198)
Difficulty: Medium
Topic: Dynamic Programming (1D)

Return the maximum money you can rob from houses along a street without robbing
two adjacent houses.

Approach:
At each house choose `max(skip = rob1, take = rob2 + money)` in O(1) space.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def rob(nums: List[int]) -> int:
    rob2, rob1 = 0, 0
    for money in nums:
        rob2, rob1 = rob1, max(rob1, rob2 + money)
    return rob1


if __name__ == "__main__":
    assert rob([1, 2, 3, 1]) == 4
    assert rob([2, 7, 9, 3, 1]) == 12
    print("All test cases passed!")
