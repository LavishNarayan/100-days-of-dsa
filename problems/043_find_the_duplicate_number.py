"""
Problem: Find the Duplicate Number (LeetCode #287)
Difficulty: Medium
Topic: Linked List Cycle Detection, Fast and Slow Pointers

Given an array of `n + 1` integers in `[1, n]`, find the single repeated number
without modifying the array and using O(1) extra space.

Approach:
Treat values as next-node pointers and apply Floyd's cycle-entrance algorithm.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def find_duplicate(nums: List[int]) -> int:
    slow = fast = 0
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break

    slow2 = 0
    while slow != slow2:
        slow = nums[slow]
        slow2 = nums[slow2]
    return slow


if __name__ == "__main__":
    assert find_duplicate([1, 3, 4, 2, 2]) == 2
    assert find_duplicate([3, 1, 3, 4, 2]) == 3
    print("All test cases passed!")
