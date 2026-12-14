"""
Problem: Max Area of Island (LeetCode #695)
Difficulty: Medium
Topic: Graphs, Grid DFS

Return the maximum area (number of connected 1s) of an island in a binary grid.

Approach:
Run DFS from each unvisited land cell to count and zero out its connected component.

Time Complexity: O(m * n)
Space Complexity: O(m * n)
"""

from typing import List


def max_area_of_island(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])

    def dfs(r: int, c: int) -> int:
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
            return 0
        grid[r][c] = 0
        return 1 + dfs(r + 1, c) + dfs(r - 1, c) + dfs(r, c + 1) + dfs(r, c - 1)

    best = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                best = max(best, dfs(r, c))
    return best


if __name__ == "__main__":
    grid = [
        [0, 0, 1, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 1, 0, 0],
        [1, 1, 0, 0, 0],
    ]
    assert max_area_of_island(grid) == 5
    print("All test cases passed!")
