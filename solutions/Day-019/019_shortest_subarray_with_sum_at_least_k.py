"""
Problem: Shortest Subarray with Sum at Least K (LeetCode #862)
Difficulty: Hard
Topic: Sliding Window, Monotonic Deque, Prefix Sum

Given an integer array `nums` (which may contain negative values) and an integer
`k`, return the length of the shortest non-empty subarray of `nums` with a sum
of at least `k`. If there is no such subarray, return `-1`.

Approach (Brute Force):
Enumerate every starting index and expand the ending index while accumulating
the subarray sum, pruning any scan that reaches the best length found so far.

Time Complexity: O(n^2)
Space Complexity: O(1)
"""

from typing import List


def shortest_subarray_brute(nums: List[int], k: int) -> int:
    """Brute-force search over subarray endpoints. Time: O(n^2), Space: O(1)."""
    n = len(nums)
    min_len = n + 1

    for start in range(n):
        window_sum = 0
        for end in range(start, n):
            if end - start + 1 >= min_len:
                break
            window_sum += nums[end]
            if window_sum >= k:
                min_len = end - start + 1
                break

    return min_len if min_len <= n else -1


if __name__ == "__main__":
    assert shortest_subarray_brute([1], 1) == 1
    assert shortest_subarray_brute([1, 2], 4) == -1
    assert shortest_subarray_brute([2, -1, 2], 3) == 3
    print("All test cases passed!")
