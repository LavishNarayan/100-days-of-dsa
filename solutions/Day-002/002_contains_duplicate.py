"""
Problem: Contains Duplicate (LeetCode #217)
Difficulty: Easy
Topic: Arrays, Hash Set

Given an integer array `nums`, return True if any value appears at least twice
in the array, and return False if every element is distinct.

Approach:
Track seen elements in a hash set; if an element is already present, return True.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List


def contains_duplicate(nums: List[int]) -> bool:
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
    print("All test cases passed!")
