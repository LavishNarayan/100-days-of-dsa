"""
Problem: Valid Parentheses (LeetCode #20)
Difficulty: Easy
Topic: Stack, Strings

Determine if a string containing `()[]{}` has properly matched and nested brackets.

Approach:
Push opening brackets onto a stack; on a closing bracket, verify the stack top
matches its expected opening pair.

Time Complexity: O(n)
Space Complexity: O(n)
"""


def is_valid(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)
    return not stack


if __name__ == "__main__":
    assert is_valid("()[]{}") is True
    assert is_valid("(]") is False
    assert is_valid("([{}])") is True
    print("All test cases passed!")
