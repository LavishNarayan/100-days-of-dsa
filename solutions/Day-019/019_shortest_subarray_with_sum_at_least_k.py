"""
Problem: Shortest Subarray with Sum at Least K (LeetCode #862)
Difficulty: Hard
Topic: Sliding Window, Monotonic Deque, Prefix Sum

Given an integer array `nums` (which may contain negative values) and an integer
`k`, return the length of the shortest non-empty subarray of `nums` with a sum
of at least `k`. If there is no such subarray, return `-1`.

Approach:
Compute prefix sums `prefix[0..n]` so any subarray sum `nums[i:j]` equals
`prefix[j] - prefix[i]`. Maintain a monotonic increasing deque of candidate
start indices:
1. Pop from the front while `prefix[j] - prefix[dq[0]] >= k` to record the
   shortest valid window ending at `j` (later `j' > j` would only be longer).
2. Pop from the back while `prefix[j] <= prefix[dq[-1]]` because `j` offers a
   smaller-or-equal prefix sum at a later index (strictly better start point).

Time Complexity: O(n)
Space Complexity: O(n)
"""

from collections import deque
from typing import Deque, List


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


def shortest_subarray(nums: List[int], k: int) -> int:
    """Optimal monotonic deque over prefix sums. Time: O(n), Space: O(n)."""
    n = len(nums)
    # O(n) time & space: build prefix sums where prefix[i] = sum(nums[:i])
    prefix: List[int] = [0] * (n + 1)
    for i, num in enumerate(nums):
        prefix[i + 1] = prefix[i] + num

    # O(n) space: stores prefix indices with strictly increasing prefix values
    dq: Deque[int] = deque()
    min_len = n + 1

    # O(n) amortized time: each index 0..n is appended and popped at most once
    for j in range(n + 1):
        while dq and prefix[j] - prefix[dq[0]] >= k:
            min_len = min(min_len, j - dq.popleft())

        while dq and prefix[j] <= prefix[dq[-1]]:
            dq.pop()

        dq.append(j)

    return min_len if min_len <= n else -1


if __name__ == "__main__":
    assert shortest_subarray([1], 1) == 1
    assert shortest_subarray([1, 2], 4) == -1
    assert shortest_subarray([2, -1, 2], 3) == 3
    assert shortest_subarray([84, -37, 32, 40, 95], 167) == 3
    print("All test cases passed!")
