"""
Problem: Longest Palindromic Substring (LeetCode #5)
Difficulty: Medium
Topic: Strings, Dynamic Programming / Expand Around Center

Return the longest palindromic substring in `s`.

Approach:
Expand outward from every odd-length center `(i, i)` and even-length center
`(i, i + 1)`, tracking the longest palindrome bounds.

Time Complexity: O(n^2)
Space Complexity: O(1)
"""


def longest_palindrome(s: str) -> str:
    best_start, best_len = 0, 0

    def expand(left: int, right: int) -> None:
        nonlocal best_start, best_len
        while left >= 0 and right < len(s) and s[left] == s[right]:
            if (right - left + 1) > best_len:
                best_start = left
                best_len = right - left + 1
            left -= 1
            right += 1

    for i in range(len(s)):
        expand(i, i)
        expand(i, i + 1)
    return s[best_start : best_start + best_len]


if __name__ == "__main__":
    assert longest_palindrome("babad") in {"bab", "aba"}
    assert longest_palindrome("cbbd") == "bb"
    print("All test cases passed!")
