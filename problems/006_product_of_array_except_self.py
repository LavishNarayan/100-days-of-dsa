"""
Problem: Product of Array Except Self (LeetCode #238)
Difficulty: Medium
Topic: Arrays, Prefix/Suffix Product

Return an array `answer` such that `answer[i]` is equal to the product of all
elements of `nums` except `nums[i]`, without using division.

Approach:
First pass fills prefix products left-to-right; second pass multiplies by
running suffix products right-to-left in O(1) extra space.

Time Complexity: O(n)
Space Complexity: O(1) auxiliary
"""

from typing import List


def product_except_self(nums: List[int]) -> List[int]:
    n = len(nums)
    result = [1] * n

    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]

    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result


if __name__ == "__main__":
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    print("All test cases passed!")
