"""
Problem: Generate Parentheses (LeetCode #22)
Difficulty: Medium
Topic: Stack, Backtracking

Given `n` pairs of parentheses, generate all combinations of well-formed parentheses.

Approach:
Backtrack by adding `(` when `open_count < n` and `)` when `close_count < open_count`.

Time Complexity: O(4^n / sqrt(n)) (Catalan number)
Space Complexity: O(n) recursion depth
"""

from typing import List


def generate_parenthesis(n: int) -> List[str]:
    result: List[str] = []
    path: List[str] = []

    def backtrack(open_count: int, close_count: int) -> None:
        if len(path) == 2 * n:
            result.append("".join(path))
            return
        if open_count < n:
            path.append("(")
            backtrack(open_count + 1, close_count)
            path.pop()
        if close_count < open_count:
            path.append(")")
            backtrack(open_count, close_count + 1)
            path.pop()

    backtrack(0, 0)
    return result


if __name__ == "__main__":
    assert sorted(generate_parenthesis(3)) == sorted(
        ["((()))", "(()())", "(())()", "()(())", "()()()"]
    )
    assert generate_parenthesis(1) == ["()"]
    print("All test cases passed!")
