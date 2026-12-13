"""
Problem: Min Stack (LeetCode #155)
Difficulty: Medium
Topic: Stack, Design

Design a stack that supports push, pop, top, and retrieving the minimum element
in O(1) time.

Approach:
Maintain a parallel `min_stack` storing the minimum value at each stack depth.

Time Complexity: O(1) for all operations
Space Complexity: O(n)
"""


class MinStack:
    def __init__(self) -> None:
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        current_min = val if not self.min_stack else min(val, self.min_stack[-1])
        self.min_stack.append(current_min)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def get_min(self) -> int:
        return self.min_stack[-1]


if __name__ == "__main__":
    ms = MinStack()
    ms.push(-2)
    ms.push(0)
    ms.push(-3)
    assert ms.get_min() == -3
    ms.pop()
    assert ms.top() == 0
    assert ms.get_min() == -2
    print("All test cases passed!")
