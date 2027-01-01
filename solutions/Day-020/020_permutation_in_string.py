"""
Problem: Permutation in String (LeetCode #567)
Difficulty: Medium
Topic: Sliding Window, Frequency Array

Return True if `s2` contains any permutation of `s1` as a substring.

Approach:
Slide a fixed window of size `len(s1)` over `s2` while comparing 26-letter
frequency arrays.

Time Complexity: O(n)
Space Complexity: O(1)
"""


def check_inclusion(s1: str, s2: str) -> bool:
    if len(s1) > len(s2):
        return False

    need = [0] * 26
    window = [0] * 26
    for i in range(len(s1)):
        need[ord(s1[i]) - ord("a")] += 1
        window[ord(s2[i]) - ord("a")] += 1

    if need == window:
        return True

    for i in range(len(s1), len(s2)):
        window[ord(s2[i]) - ord("a")] += 1
        window[ord(s2[i - len(s1)]) - ord("a")] -= 1
        if need == window:
            return True
    return False


if __name__ == "__main__":
    assert check_inclusion("ab", "eidbaooo") is True
    assert check_inclusion("ab", "eidboaoo") is False
    print("All test cases passed!")
