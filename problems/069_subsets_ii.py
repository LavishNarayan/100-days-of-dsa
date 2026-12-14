"""
Problem: Subsets II (LeetCode #90)
Difficulty: Medium
Topic: Backtracking, Sorting

Return all possible unique subsets of an integer array that may contain duplicates.

Approach:
Sort `nums`, then skip duplicate values at the same recursion level (`i > start`).

Time Complexity: O(n * 2^n)
Space Complexity: O(n)
"""

from typing import List


def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    nums.sort()
    result: List[List[int]] = []
    path: List[int] = []

    def backtrack(start: int) -> None:
        result.append(path.copy())
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    return result


if __name__ == "__main__":
    assert subsets_with_dup([1, 2, 2]) == [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
    print("All test cases passed!")
