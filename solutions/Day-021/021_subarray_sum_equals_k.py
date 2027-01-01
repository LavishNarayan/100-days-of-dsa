"""
Problem: Subarray Sum Equals K (LeetCode #560)
Difficulty: Medium
Topic: Arrays, Hash Map, Prefix Sum

Given an integer array `nums` and an integer `k`, return the total number of
contiguous, non-empty subarrays whose sum equals `k`.

Notes:
- `nums` may contain negative numbers and zeros, so a two-pointer sliding
  window does not work (window sums are not monotonic).

Approach (baseline):
Fix every start index and extend the end index while keeping a running sum,
counting each window whose sum equals `k`.

Time Complexity: O(n^2)
Space Complexity: O(1)
"""

from typing import List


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


if __name__ == "__main__":
    assert subarray_sum_brute([1, 1, 1], 2) == 2
    assert subarray_sum_brute([1, 2, 3], 3) == 2
    print("All test cases passed!")
