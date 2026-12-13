"""
Problem: House Robber II (LeetCode #213)
Difficulty: Medium
Topic: Dynamic Programming (1D)

Houses are arranged in a circle (first and last are adjacent). Return the
maximum amount you can rob without alerting the police.

Approach:
Take the maximum of linear House Robber on `nums[:-1]` and `nums[1:]`.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def rob_circle(nums: List[int]) -> int:
    if len(nums) == 1:
        return nums[0]

    def rob_linear(arr: List[int]) -> int:
        rob2, rob1 = 0, 0
        for money in arr:
            rob2, rob1 = rob1, max(rob1, rob2 + money)
        return rob1

    return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))


if __name__ == "__main__":
    assert rob_circle([2, 3, 2]) == 3
    assert rob_circle([1, 2, 3, 1]) == 4
    assert rob_circle([1, 2, 3]) == 3
    print("All test cases passed!")
