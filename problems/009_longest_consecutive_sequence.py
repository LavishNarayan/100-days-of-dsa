"""
Problem: Longest Consecutive Sequence (LeetCode #128)
Difficulty: Medium
Topic: Arrays, Hash Set

Given an unsorted array of integers `nums`, return the length of the longest
consecutive elements sequence in O(n) time.

Approach:
Store all numbers in a set. Only start counting upward when `num - 1` is not in
the set (marking the start of a sequence).

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List


def longest_consecutive(nums: List[int]) -> int:
    num_set = set(nums)
    best = 0

    for num in num_set:
        if num - 1 not in num_set:
            length = 1
            while num + length in num_set:
                length += 1
            best = max(best, length)
    return best


if __name__ == "__main__":
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert longest_consecutive([]) == 0
    print("All test cases passed!")
