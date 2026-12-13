"""
Problem: Pacific Atlantic Water Flow (LeetCode #417)
Difficulty: Medium
Topic: Graphs, DFS

Find all grid coordinates where rainwater can flow downhill (<= height) to both
the Pacific (top/left edges) and Atlantic (bottom/right edges) oceans.

Approach:
Reverse the flow: run DFS uphill from both ocean borders and return the
intersection of reachable coordinate sets.

Time Complexity: O(m * n)
Space Complexity: O(m * n)
"""

from typing import List, Set, Tuple


def pacific_atlantic(heights: List[List[int]]) -> List[List[int]]:
    rows, cols = len(heights), len(heights[0])
    pacific: Set[Tuple[int, int]] = set()
    atlantic: Set[Tuple[int, int]] = set()

    def dfs(r: int, c: int, visited: Set[Tuple[int, int]], prev_height: int) -> None:
        if (
            r < 0
            or r >= rows
            or c < 0
            or c >= cols
            or (r, c) in visited
            or heights[r][c] < prev_height
        ):
            return
        visited.add((r, c))
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            dfs(r + dr, c + dc, visited, heights[r][c])

    for c in range(cols):
        dfs(0, c, pacific, heights[0][c])
        dfs(rows - 1, c, atlantic, heights[rows - 1][c])
    for r in range(rows):
        dfs(r, 0, pacific, heights[r][0])
        dfs(r, cols - 1, atlantic, heights[r][cols - 1])

    return sorted([r, c] for r, c in (pacific & atlantic))


if __name__ == "__main__":
    grid = [
        [1, 2, 2, 3, 5],
        [3, 2, 3, 4, 4],
        [2, 4, 5, 3, 1],
        [6, 7, 1, 4, 5],
        [5, 1, 1, 2, 4],
    ]
    expected = [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
    assert pacific_atlantic(grid) == expected
    print("All test cases passed!")
