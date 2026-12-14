"""
Problem: Maximum Subarray (LeetCode #53)
Difficulty: Medium
Topic: Greedy, Kadane's Algorithm

Find the contiguous subarray with the largest sum and return its sum.

Approach:
Kadane's algorithm resets the running sum whenever it drops below the current element.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def max_subarray(nums: List[int]) -> int:
    best = curr = nums[0]
    for num in nums[1:]:
        curr = max(num, curr + num)
        best = max(best, curr)
    return best


if __name__ == "__main__":
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray([1]) == 1
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    print("All test cases passed!")
