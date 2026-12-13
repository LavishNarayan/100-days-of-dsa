"""
Problem: Number of Islands (LeetCode #200)
Difficulty: Medium
Topic: Graphs, Grid DFS

Count the number of connected islands (`'1'`) surrounded by water (`'0'`) in a 2D grid.

Approach:
Iterate through every cell; whenever land (`'1'`) is found, increment island count
and flood-fill all connected land cells to `'0'` via DFS.

Time Complexity: O(m * n)
Space Complexity: O(m * n) worst-case recursion stack
"""

from typing import List


def num_islands(grid: List[List[str]]) -> int:
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    islands = 0

    def sink(r: int, c: int) -> None:
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != "1":
            return
        grid[r][c] = "0"
        sink(r + 1, c)
        sink(r - 1, c)
        sink(r, c + 1)
        sink(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                islands += 1
                sink(r, c)
    return islands


if __name__ == "__main__":
    g = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    assert num_islands(g) == 3
    print("All test cases passed!")
