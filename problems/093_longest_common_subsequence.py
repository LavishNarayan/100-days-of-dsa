"""
Problem: Longest Common Subsequence (LeetCode #1143)
Difficulty: Medium
Topic: Dynamic Programming (2D Strings)

Return the length of the longest common subsequence of two strings `text1` and `text2`.

Approach:
2D DP table where matching characters add 1 to `dp[i-1][j-1]`, else take
`max(dp[i-1][j], dp[i][j-1])`.

Time Complexity: O(m * n)
Space Complexity: O(m * n)
"""


def longest_common_subsequence(text1: str, text2: str) -> int:
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


if __name__ == "__main__":
    assert longest_common_subsequence("abcde", "ace") == 3
    assert longest_common_subsequence("abc", "abc") == 3
    assert longest_common_subsequence("abc", "def") == 0
    print("All test cases passed!")
