"""
Problem: Palindrome Partitioning (LeetCode #131)
Difficulty: Medium
Topic: Backtracking, Strings

Partition string `s` such that every substring in the partition is a palindrome.
Return all possible palindrome partitionings.

Approach:
Backtrack from `start`, trying every end index `end` where `s[start:end+1]` is
a palindrome.

Time Complexity: O(n * 2^n)
Space Complexity: O(n)
"""

from typing import List


def partition(s: str) -> List[List[str]]:
    result: List[List[str]] = []
    path: List[str] = []

    def backtrack(start: int) -> None:
        if start == len(s):
            result.append(path.copy())
            return
        for end in range(start + 1, len(s) + 1):
            sub = s[start:end]
            if sub == sub[::-1]:
                path.append(sub)
                backtrack(end)
                path.pop()

    backtrack(0)
    return result


if __name__ == "__main__":
    assert partition("aab") == [["a", "a", "b"], ["aa", "b"]]
    assert partition("a") == [["a"]]
    print("All test cases passed!")
