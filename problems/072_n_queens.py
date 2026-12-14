"""
Problem: N-Queens (LeetCode #51)
Difficulty: Hard
Topic: Backtracking

Place `n` queens on an n x n chessboard so no two queens attack each other.
Return all distinct board configurations.

Approach:
Place one queen per row while tracking occupied columns, positive diagonals
(`r + c`), and negative diagonals (`r - c`) in O(1) lookup sets.

Time Complexity: O(n!)
Space Complexity: O(n^2)
"""

from typing import List


def solve_n_queens(n: int) -> List[List[str]]:
    cols = set()
    pos_diag = set()
    neg_diag = set()
    board = [["."] * n for _ in range(n)]
    result: List[List[str]] = []

    def backtrack(r: int) -> None:
        if r == n:
            result.append(["".join(row) for row in board])
            return
        for c in range(n):
            if c in cols or (r + c) in pos_diag or (r - c) in neg_diag:
                continue
            cols.add(c)
            pos_diag.add(r + c)
            neg_diag.add(r - c)
            board[r][c] = "Q"
            backtrack(r + 1)
            board[r][c] = "."
            cols.remove(c)
            pos_diag.remove(r + c)
            neg_diag.remove(r - c)

    backtrack(0)
    return result


if __name__ == "__main__":
    assert len(solve_n_queens(4)) == 2
    assert solve_n_queens(1) == [["Q"]]
    print("All test cases passed!")
