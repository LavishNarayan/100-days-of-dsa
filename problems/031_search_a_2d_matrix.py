"""
Problem: Search a 2D Matrix (LeetCode #74)
Difficulty: Medium
Topic: Binary Search, Matrix

Search for `target` in an m x n sorted matrix where each row starts larger than
the previous row's end.

Approach:
Treat the 2D matrix as a flattened sorted 1D array of length `m * n` and run
standard binary search using `divmod(mid, cols)`.

Time Complexity: O(log(m * n))
Space Complexity: O(1)
"""

from typing import List


def search_matrix(matrix: List[List[int]], target: int) -> bool:
    rows, cols = len(matrix), len(matrix[0])
    left, right = 0, rows * cols - 1

    while left <= right:
        mid = left + (right - left) // 2
        r, c = divmod(mid, cols)
        val = matrix[r][c]
        if val == target:
            return True
        if val < target:
            left = mid + 1
        else:
            right = mid - 1
    return False


if __name__ == "__main__":
    mat = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    assert search_matrix(mat, 3) is True
    assert search_matrix(mat, 13) is False
    print("All test cases passed!")
