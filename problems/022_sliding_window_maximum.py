"""
Problem: Sliding Window Maximum (LeetCode #239)
Difficulty: Hard
Topic: Sliding Window, Monotonic Deque

Return the maximum value in every sliding window of size `k` across `nums`.

Approach:
Maintain a monotonic decreasing deque of indices so the front always holds the
index of the current window's maximum.

Time Complexity: O(n)
Space Complexity: O(k)
"""

from collections import deque
from typing import List


def max_sliding_window(nums: List[int], k: int) -> List[int]:
    dq = deque()
    result: List[int] = []

    for i, num in enumerate(nums):
        while dq and nums[dq[-1]] <= num:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result


if __name__ == "__main__":
    assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert max_sliding_window([1], 1) == [1]
    print("All test cases passed!")
