"""
Problem: Valid Anagram (LeetCode #242)
Difficulty: Easy
Topic: Strings, Hash Map

Given two strings `s` and `t`, return True if `t` is an anagram of `s`,
and False otherwise.

Approach:
Count character frequencies in both strings and compare them.

Time Complexity: O(n)
Space Complexity: O(1) (at most 26 lowercase letters)
"""

from collections import Counter


def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)


if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram") is True
    assert is_anagram("rat", "car") is False
    assert is_anagram("a", "ab") is False
    print("All test cases passed!")
