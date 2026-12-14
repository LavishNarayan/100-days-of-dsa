"""
Problem: Search in Rotated Sorted Array (LeetCode #33)
Difficulty: Medium
Topic: Binary Search

Return the index of `target` in a rotated sorted array with distinct integers,
or -1 if not found.

Approach:
At each step, one half `[left..mid]` or `[mid..right]` is guaranteed to be sorted.
Check whether `target` falls within the sorted half to narrow the search.

Time Complexity: O(log n)
Space Complexity: O(1)
"""

from typing import List


def search_rotated(nums: List[int], target: int) -> int:
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid

        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1


if __name__ == "__main__":
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert search_rotated([1], 0) == -1
    print("All test cases passed!")
