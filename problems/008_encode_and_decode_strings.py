"""
Problem: Encode and Decode Strings (LeetCode #271)
Difficulty: Medium
Topic: Strings, Design

Design an algorithm to encode a list of strings to a single string and decode it back.

Approach:
Length-prefix each string with `<length>#<string>` so any character (including `#`)
inside the string is handled safely.

Time Complexity: O(n) for both encode and decode
Space Complexity: O(n)
"""

from typing import List


def encode(strs: List[str]) -> str:
    return "".join(f"{len(s)}#{s}" for s in strs)


def decode(encoded: str) -> List[str]:
    result: List[str] = []
    i = 0
    while i < len(encoded):
        j = encoded.index("#", i)
        length = int(encoded[i:j])
        start = j + 1
        result.append(encoded[start : start + length])
        i = start + length
    return result


if __name__ == "__main__":
    sample = ["hello", "world#123", "", "4#test"]
    assert decode(encode(sample)) == sample
    assert decode(encode([])) == []
    print("All test cases passed!")
