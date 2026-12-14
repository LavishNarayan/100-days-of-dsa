"""
Problem: Word Search (LeetCode #79)
Difficulty: Medium
Topic: Backtracking, Matrix DFS

Return True if `word` exists in an m x n character grid by moving horizontally
or vertically without reusing the same cell.

Approach:
Run DFS backtracking from every cell matching `word[0]`, temporarily marking
visited cells in-place and restoring them on backtrack.

Time Complexity: O(m * n * 3^L), where L is word length
Space Complexity: O(L)
"""

from typing import List


def exist(board: List[List[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    def dfs(r: int, c: int, idx: int) -> bool:
        if idx == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[idx]:
            return False

        temp = board[r][c]
        board[r][c] = "#"
        found = (
            dfs(r + 1, c, idx + 1)
            or dfs(r - 1, c, idx + 1)
            or dfs(r, c + 1, idx + 1)
            or dfs(r, c - 1, idx + 1)
        )
        board[r][c] = temp
        return found

    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0):
                return True
    return False


if __name__ == "__main__":
    grid = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
    assert exist(grid, "ABCCED") is True
    assert exist(grid, "SEE") is True
    assert exist(grid, "ABCB") is False
    print("All test cases passed!")
