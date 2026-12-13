"""
Problem: Two Sum II - Input Array Is Sorted (LeetCode #167)
Difficulty: Medium
Topic: Two Pointers, Arrays

Given a 1-indexed sorted array `numbers`, find two numbers that add up to `target`
and return their 1-based indices.

Approach:
Use two pointers at the ends of the sorted array, moving left up if the sum is
too small and right down if the sum is too large.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def two_sum_sorted(numbers: List[int], target: int) -> List[int]:
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1
    return []


if __name__ == "__main__":
    assert two_sum_sorted([2, 7, 11, 15], 9) == [1, 2]
    assert two_sum_sorted([2, 3, 4], 6) == [1, 3]
    assert two_sum_sorted([-1, 0], -1) == [1, 2]
    print("All test cases passed!")
