"""
Problem: Rotate Image (LeetCode #48)
Difficulty: Medium
Topic: Matrix, Math

Rotate an `n x n` 2D matrix by 90 degrees clockwise in-place.

Approach:
Transpose the matrix across its main diagonal, then reverse each row.

Time Complexity: O(n^2)
Space Complexity: O(1)
"""

from typing import List


def rotate(matrix: List[List[int]]) -> None:
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for row in matrix:
        row.reverse()


if __name__ == "__main__":
    mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    rotate(mat)
    assert mat == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    print("All test cases passed!")
