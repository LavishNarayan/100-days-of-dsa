"""
Problem: Rotting Oranges (LeetCode #994)
Difficulty: Medium
Topic: Graphs, Multi-Source BFS

Return the minimum minutes until no fresh orange (`1`) remains when rotten
oranges (`2`) infect adjacent fresh oranges each minute, or `-1` if impossible.

Approach:
Push all initially rotten oranges into a BFS queue and expand level by level,
decrementing the count of fresh oranges.

Time Complexity: O(m * n)
Space Complexity: O(m * n)
"""

from collections import deque
from typing import List


def oranges_rotting(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    q = deque()
    fresh = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                q.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1

    minutes = 0
    while q and fresh > 0:
        for _ in range(len(q)):
            r, c = q.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    q.append((nr, nc))
        minutes += 1

    return minutes if fresh == 0 else -1


if __name__ == "__main__":
    assert oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4
    assert oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1
    assert oranges_rotting([[0, 2]]) == 0
    print("All test cases passed!")
