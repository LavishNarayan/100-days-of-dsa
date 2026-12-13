"""
Problem: Last Stone Weight (LeetCode #1046)
Difficulty: Easy
Topic: Heap / Priority Queue

Repeatedly smash the two heaviest stones together until at most one remains,
returning its weight (or 0 if none remain).

Approach:
Simulate a max-heap by storing negated weights in Python's `heapq` min-heap.

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

import heapq
from typing import List


def last_stone_weight(stones: List[int]) -> int:
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        y = -heapq.heappop(heap)
        x = -heapq.heappop(heap)
        if y != x:
            heapq.heappush(heap, -(y - x))
    return -heap[0] if heap else 0


if __name__ == "__main__":
    assert last_stone_weight([2, 7, 4, 1, 8, 1]) == 1
    assert last_stone_weight([1]) == 1
    print("All test cases passed!")
