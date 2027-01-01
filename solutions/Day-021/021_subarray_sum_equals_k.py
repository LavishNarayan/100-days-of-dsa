"""
Problem: Subarray Sum Equals K (LeetCode #560)
Difficulty: Medium
Topic: Arrays, Hash Map, Prefix Sum

Given an integer array `nums` and an integer `k`, return the total number of
contiguous, non-empty subarrays whose sum equals `k`.

Notes:
- `nums` may contain negative numbers and zeros, so a two-pointer sliding
  window does not work (window sums are not monotonic).

Approach (optimal):
Let `prefix[j]` be the sum of `nums[:j]`. A subarray `nums[i:j]` sums to `k`
exactly when `prefix[i] == prefix[j] - k`. Scan left to right, keeping a hash
map from each prefix sum seen so far to how many times it occurred. At each
position, the number of valid subarrays ending here equals
`seen[running - k]`. Seeding the map with `{0: 1}` counts subarrays that
start at index 0.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from collections import defaultdict
from typing import DefaultDict, List


def subarray_sum_brute(nums: List[int], k: int) -> int:
    """Brute-force over all (start, end) pairs. Time: O(n^2), Space: O(1)."""
    count = 0
    n = len(nums)

    for start in range(n):
        running = 0
        for end in range(start, n):
            running += nums[end]
            if running == k:
                count += 1

    return count


def subarray_sum(nums: List[int], k: int) -> int:
    """Prefix sums + hash map of prefix-sum frequencies. Time: O(n), Space: O(n)."""
    # O(n) space: at most n + 1 distinct prefix sums are stored
    seen: DefaultDict[int, int] = defaultdict(int)
    seen[0] = 1  # empty prefix, so subarrays starting at index 0 are counted
    running = 0
    count = 0

    # O(n) time: one pass with O(1) average hash-map work per element
    for num in nums:
        running += num
        # Every earlier prefix equal to `running - k` closes a subarray summing to k
        count += seen.get(running - k, 0)
        # Record the current prefix only AFTER querying, so the subarray is non-empty
        seen[running] += 1

    return count


if __name__ == "__main__":
    assert subarray_sum([1, 1, 1], 2) == 2
    assert subarray_sum([1, 2, 3], 3) == 2
    assert subarray_sum([1, -1, 0], 0) == 3
    print("All test cases passed!")
