"""
Problem: Maximum Product Subarray (LeetCode #152)
Difficulty: Medium
Topic: Dynamic Programming, Arrays

Find the contiguous subarray within `nums` that has the largest product.

Approach:
Track both running `cur_max` and `cur_min` products at every index because a
negative number can flip the smallest product into the largest.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def max_product(nums: List[int]) -> int:
    best = cur_max = cur_min = nums[0]
    for num in nums[1:]:
        candidates = (num, cur_max * num, cur_min * num)
        cur_max = max(candidates)
        cur_min = min(candidates)
        best = max(best, cur_max)
    return best


if __name__ == "__main__":
    assert max_product([2, 3, -2, 4]) == 6
    assert max_product([-2, 0, -1]) == 0
    assert max_product([-2, 3, -4]) == 24
    print("All test cases passed!")
