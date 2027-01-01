"""
Problem: Top K Frequent Elements (LeetCode #347) - Alternative Solution
Difficulty: Medium
Topic: Arrays, Hash Map, Heap

Given an integer array `nums` and an integer `k`, return the `k` most frequent
elements. The answer may be returned in any order.

Approach (alternative to the bucket sort in Day-005):
Count frequencies with a hash map, then use `heapq.nlargest`, which keeps a
min-heap of size `k` over the distinct values. Each distinct value costs
O(log k) to push/pop, so the heap never grows beyond `k` entries.
This beats a full sort when `k` is much smaller than the number of distinct
values `m`, and works without allocating `n + 1` buckets.

Time Complexity: O(n + m log k), where m = number of distinct values (<= n)
Space Complexity: O(n) for the frequency map (+ O(k) for the heap)
"""

import heapq
from collections import Counter
from typing import List


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    """Counter + size-k min-heap. Time: O(n + m log k), Space: O(n)."""
    if k <= 0 or not nums:
        return []

    # O(n) time, O(m) space: value -> frequency
    counts = Counter(nums)

    # O(m log k) time, O(k) space: heap of the k highest-frequency values
    return heapq.nlargest(k, counts.keys(), key=counts.__getitem__)


if __name__ == "__main__":
    assert set(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == {1, 2}
    assert top_k_frequent([1], 1) == [1]
    assert top_k_frequent([], 3) == []
    print("All test cases passed!")
