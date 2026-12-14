"""
Problem: Find Minimum in Rotated Sorted Array (LeetCode #153)
Difficulty: Medium
Topic: Binary Search

Find the minimum element in a rotated sorted array with unique elements in O(log n).

Approach:
Compare `nums[mid]` with `nums[right]`. If `nums[mid] > nums[right]`, the minimum
must lie in the right half; otherwise it lies at or left of `mid`.

Time Complexity: O(log n)
Space Complexity: O(1)
"""

from typing import List


def find_min(nums: List[int]) -> int:
    left, right = 0, len(nums) - 1
    while left < right:
        mid = left + (right - left) // 2
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    return nums[left]


if __name__ == "__main__":
    assert find_min([3, 4, 5, 1, 2]) == 1
    assert find_min([4, 5, 6, 7, 0, 1, 2]) == 0
    assert find_min([11, 13, 15, 17]) == 11
    print("All test cases passed!")
