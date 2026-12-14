"""
Problem: Permutations (LeetCode #46)
Difficulty: Medium
Topic: Backtracking

Given an array `nums` of distinct integers, return all possible permutations.

Approach:
Backtrack by swapping elements into the current `start` position and undoing the
swap on unwind.

Time Complexity: O(n * n!)
Space Complexity: O(n) recursion depth
"""

from typing import List


def permute(nums: List[int]) -> List[List[int]]:
    result: List[List[int]] = []

    def backtrack(start: int) -> None:
        if start == len(nums):
            result.append(nums.copy())
            return
        for i in range(start, len(nums)):
            nums[start], nums[i] = nums[i], nums[start]
            backtrack(start + 1)
            nums[start], nums[i] = nums[i], nums[start]

    backtrack(0)
    return result


if __name__ == "__main__":
    res = permute([1, 2, 3])
    assert len(res) == 6
    assert sorted(res) == [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    print("All test cases passed!")
