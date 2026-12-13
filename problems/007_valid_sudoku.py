"""
Problem: Valid Sudoku (LeetCode #36)
Difficulty: Medium
Topic: Matrix, Hash Set

Determine if a 9x9 Sudoku board is valid based on filled cells only.

Approach:
Maintain hash sets for each row, column, and 3x3 sub-box.

Time Complexity: O(1) (fixed 9x9 board)
Space Complexity: O(1)
"""

from collections import defaultdict
from typing import List


def is_valid_sudoku(board: List[List[str]]) -> bool:
    rows = defaultdict(set)
    cols = defaultdict(set)
    boxes = defaultdict(set)

    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val == ".":
                continue
            box_id = (r // 3, c // 3)
            if val in rows[r] or val in cols[c] or val in boxes[box_id]:
                return False
            rows[r].add(val)
            cols[c].add(val)
            boxes[box_id].add(val)
    return True


if __name__ == "__main__":
    valid_board = [
        ["5","3",".",".","7",".",".",".","."],
        ["6",".",".","1","9","5",".",".","."],
        [".","9","8",".",".",".",".","6","."],
        ["8",".",".",".","6",".",".",".","3"],
        ["4",".",".","8",".","3",".",".","1"],
        ["7",".",".",".","2",".",".",".","6"],
        [".","6",".",".",".",".","2","8","."],
        [".",".",".","4","1","9",".",".","5"],
        [".",".",".",".","8",".",".","7","9"],
    ]
    assert is_valid_sudoku(valid_board) is True
    valid_board[0][0] = "8"
    assert is_valid_sudoku(valid_board) is False
    print("All test cases passed!")
