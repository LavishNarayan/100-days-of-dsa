"""
Problem: Binary Search (LeetCode #704)
Difficulty: Easy
Topic: Binary Search

Search for `target` in an ascending sorted integer array `nums` in O(log n) time.

Approach:
Repeatedly halve the search interval `[left, right]` by comparing `nums[mid]`
with `target`.

Time Complexity: O(log n)
Space Complexity: O(1)
"""

from typing import List


def search(nums: List[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    assert search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert search([-1, 0, 3, 5, 9, 12], 2) == -1
    print("All test cases passed!")
