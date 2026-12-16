"""
Problem: Group Anagrams (LeetCode #49)
Difficulty: Medium
Topic: Arrays, Hash Map, Strings

Given an array of strings `strs`, group the anagrams together.

Approach:
Use a 26-element character frequency tuple as the hash map key for each string.

Time Complexity: O(n * k), where k is max string length
Space Complexity: O(n * k)
"""

from collections import defaultdict
from typing import List


def group_anagrams(strs: List[str]) -> List[List[str]]:
    groups = defaultdict(list)
    for word in strs:
        count = [0] * 26
        for ch in word:
            count[ord(ch) - ord("a")] += 1
        groups[tuple(count)].append(word)
    return list(groups.values())


if __name__ == "__main__":
    res = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    normalized = sorted(sorted(g) for g in res)
    assert normalized == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert group_anagrams([""]) == [[""]]
    print("All test cases passed!")
