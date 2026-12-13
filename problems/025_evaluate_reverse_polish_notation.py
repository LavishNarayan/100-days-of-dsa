"""
Problem: Evaluate Reverse Polish Notation (LeetCode #150)
Difficulty: Medium
Topic: Stack, Math

Evaluate the value of an arithmetic expression in Reverse Polish Notation.
Division between two integers truncates toward zero.

Approach:
Push operands onto a stack; pop two operands whenever an operator is read and
push the computed result back.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List


def eval_rpn(tokens: List[str]) -> int:
    stack: List[int] = []
    for token in tokens:
        if token in {"+", "-", "*", "/"}:
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))
        else:
            stack.append(int(token))
    return stack[0]


if __name__ == "__main__":
    assert eval_rpn(["2", "1", "+", "3", "*"]) == 9
    assert eval_rpn(["4", "13", "5", "/", "+"]) == 6
    assert eval_rpn(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
    print("All test cases passed!")
