"""
Problem: Longest Substring Without Repeating Characters (LeetCode #3)
Difficulty: Medium
Topic: Sliding Window, Hash Map

Find the length of the longest substring without duplicate characters.

Approach:
Maintain a sliding window `[left, right]` and a hash map of each character's
last seen index to jump `left` past duplicates in O(1).

Time Complexity: O(n)
Space Complexity: O(min(n, alphabet))
"""


def length_of_longest_substring(s: str) -> int:
    last_seen = {}
    left = 0
    best = 0

    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3
    print("All test cases passed!")
