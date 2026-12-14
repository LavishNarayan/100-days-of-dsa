"""
Problem: Word Break (LeetCode #139)
Difficulty: Medium
Topic: Dynamic Programming, Strings

Return True if string `s` can be segmented into a sequence of dictionary words.

Approach:
`dp[i]` is True if prefix `s[:i]` can be segmented. Check dictionary words ending at `i`.

Time Complexity: O(n * m * k)
Space Complexity: O(n)
"""

from typing import List


def word_break(s: str, word_dict: List[str]) -> bool:
    word_set = set(word_dict)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True

    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    return dp[n]


if __name__ == "__main__":
    assert word_break("leetcode", ["leet", "code"]) is True
    assert word_break("applepenapple", ["apple", "pen"]) is True
    assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    print("All test cases passed!")
