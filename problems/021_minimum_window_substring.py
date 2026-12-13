"""
Problem: Minimum Window Substring (LeetCode #76)
Difficulty: Hard
Topic: Sliding Window, Hash Map

Return the minimum window substring of `s` such that every character in `t`
(including duplicates) is included in the window.

Approach:
Expand `right` until all required character counts are satisfied, then contract
`left` greedily to minimize window size.

Time Complexity: O(|s| + |t|)
Space Complexity: O(|s| + |t|)
"""

from collections import Counter


def min_window(s: str, t: str) -> str:
    if not s or not t:
        return ""

    need = Counter(t)
    window = {}
    have = 0
    required = len(need)
    best_len = float("inf")
    best_range = (0, 0)
    left = 0

    for right, ch in enumerate(s):
        window[ch] = window.get(ch, 0) + 1
        if ch in need and window[ch] == need[ch]:
            have += 1

        while have == required:
            if (right - left + 1) < best_len:
                best_len = right - left + 1
                best_range = (left, right)
            left_ch = s[left]
            window[left_ch] -= 1
            if left_ch in need and window[left_ch] < need[left_ch]:
                have -= 1
            left += 1

    start, end = best_range
    return s[start : end + 1] if best_len != float("inf") else ""


if __name__ == "__main__":
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert min_window("a", "a") == "a"
    assert min_window("a", "aa") == ""
    print("All test cases passed!")
