"""
Problem: Subsets (LeetCode #78)
Difficulty: Medium
Topic: Backtracking

Given an integer array `nums` of unique elements, return all possible subsets (the power set).

Approach:
Use DFS backtracking deciding at each index whether to include or skip `nums[i]`.

Time Complexity: O(n * 2^n)
Space Complexity: O(n) recursion stack
"""

from typing import List


def subsets(nums: List[int]) -> List[List[int]]:
    result: List[List[int]] = []
    path: List[int] = []

    def dfs(index: int) -> None:
        if index == len(nums):
            result.append(path.copy())
            return
        path.append(nums[index])
        dfs(index + 1)
        path.pop()
        dfs(index + 1)

    dfs(0)
    return result


if __name__ == "__main__":
    res = subsets([1, 2, 3])
    assert len(res) == 8
    assert sorted(res) == sorted([[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
    print("All test cases passed!")
