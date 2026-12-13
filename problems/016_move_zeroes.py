"""
Problem: Move Zeroes (LeetCode #283)
Difficulty: Easy
Topic: Two Pointers, Arrays

Move all 0s to the end of `nums` in-place while maintaining the relative order
of non-zero elements.

Approach:
Keep a `write` pointer for the next non-zero slot and swap whenever a non-zero
element is encountered.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def move_zeroes(nums: List[int]) -> None:
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1


if __name__ == "__main__":
    arr = [0, 1, 0, 3, 12]
    move_zeroes(arr)
    assert arr == [1, 3, 12, 0, 0]
    arr2 = [0]
    move_zeroes(arr2)
    assert arr2 == [0]
    print("All test cases passed!")
