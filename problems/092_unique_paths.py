"""
Problem: Unique Paths (LeetCode #62)
Difficulty: Medium
Topic: Dynamic Programming (2D Grid)

Count distinct paths from top-left to bottom-right of an `m x n` grid moving
only right or down.

Approach:
Compress 2D DP to a single 1D row array where `row[c] += row[c - 1]`.

Time Complexity: O(m * n)
Space Complexity: O(n)
"""


def unique_paths(m: int, n: int) -> int:
    row = [1] * n
    for _ in range(1, m):
        for c in range(1, n):
            row[c] += row[c - 1]
    return row[-1]


if __name__ == "__main__":
    assert unique_paths(3, 7) == 28
    assert unique_paths(3, 2) == 3
    print("All test cases passed!")
