"""
Problem: K Closest Points to Origin (LeetCode #973)
Difficulty: Medium
Topic: Heap / Priority Queue, Geometry

Return the `k` closest points to the origin `(0, 0)` using Euclidean distance.

Approach:
Maintain a max-heap of size `k` keyed by `-dist_squared` so the farthest among
the current `k` candidates is evicted in O(log k).

Time Complexity: O(n log k)
Space Complexity: O(k)
"""

import heapq
from typing import List


def k_closest(points: List[List[int]], k: int) -> List[List[int]]:
    heap: List[tuple[int, int, int]] = []
    for x, y in points:
        neg_dist = -(x * x + y * y)
        if len(heap) < k:
            heapq.heappush(heap, (neg_dist, x, y))
        elif neg_dist > heap[0][0]:
            heapq.heapreplace(heap, (neg_dist, x, y))
    return [[x, y] for _, x, y in heap]


if __name__ == "__main__":
    assert k_closest([[1, 3], [-2, 2]], 1) == [[-2, 2]]
    res = sorted(k_closest([[3, 3], [5, -1], [-2, 4]], 2))
    assert res == sorted([[3, 3], [-2, 4]])
    print("All test cases passed!")
