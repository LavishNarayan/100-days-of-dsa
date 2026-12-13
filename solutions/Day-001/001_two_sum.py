"""
Problem: Two Sum (LeetCode #1)
Difficulty: Easy
Topic: Arrays, Hash Map

Given an array of integers `nums` and an integer `target`, return the indices
of the two numbers such that they add up to `target`.

Approach:
Use a hash map to store each visited number and its index. For each element,
check if `target - num` is already in the map.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    seen = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], index]
        seen[num] = index
    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    print("All test cases passed!")
