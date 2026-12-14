"""
Problem: Longest Increasing Subsequence (LeetCode #300)
Difficulty: Medium
Topic: Dynamic Programming, Binary Search

Return the length of the longest strictly increasing subsequence in `nums`.

Approach:
Patience sorting: maintain `tails` where `tails[i]` is the smallest ending value
of an increasing subsequence of length `i + 1`, updating via `bisect_left`.

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

from bisect import bisect_left
from typing import List


def length_of_lis(nums: List[int]) -> int:
    tails: List[int] = []
    for num in nums:
        idx = bisect_left(tails, num)
        if idx == len(tails):
            tails.append(num)
        else:
            tails[idx] = num
    return len(tails)


if __name__ == "__main__":
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4
    assert length_of_lis([7, 7, 7, 7]) == 1
    print("All test cases passed!")
