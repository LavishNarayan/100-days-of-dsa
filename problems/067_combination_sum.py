"""
Problem: Combination Sum (LeetCode #39)
Difficulty: Medium
Topic: Backtracking

Return all unique combinations of `candidates` that sum to `target`, where the
same number may be chosen an unlimited number of times.

Approach:
Sort candidates for early pruning and backtrack with index `start` so elements
can be reused without generating duplicate permutations.

Time Complexity: O(2^(target / min_val))
Space Complexity: O(target / min_val)
"""

from typing import List


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    candidates.sort()
    result: List[List[int]] = []
    path: List[int] = []

    def backtrack(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(path.copy())
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            backtrack(i, remaining - candidates[i])
            path.pop()

    backtrack(0, target)
    return result


if __name__ == "__main__":
    assert combination_sum([2, 3, 6, 7], 7) == [[2, 2, 3], [7]]
    assert combination_sum([2, 3, 5], 8) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    print("All test cases passed!")
