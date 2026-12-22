"""
Problem: Majority Element (LeetCode #169)
Difficulty: Easy
Topic: Arrays, Boyer-Moore Voting

Given an array `nums` of size n, return the element that appears more than n // 2 times.

Approach:
Boyer-Moore Voting Algorithm tracks a candidate and running balance in O(1) space.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def majority_element(nums: List[int]) -> int:
    candidate = 0
    count = 0
    for num in nums:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1
    return candidate


if __name__ == "__main__":
    assert majority_element([3, 2, 3]) == 3
    assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2
    print("All test cases passed!")
