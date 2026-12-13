"""
Problem: Kth Largest Element in a Stream (LeetCode #703)
Difficulty: Easy
Topic: Heap / Priority Queue, Design

Design a class that finds the kth largest element in a stream of integers.

Approach:
Maintain a min-heap of size at most `k`; the root (`heap[0]`) is always the kth
largest element.

Time Complexity: O(n log k) init, O(log k) per add
Space Complexity: O(k)
"""

import heapq
from typing import List


class KthLargest:
    def __init__(self, k: int, nums: List[int]) -> None:
        self.k = k
        self.heap = list(nums)
        heapq.heapify(self.heap)
        while len(self.heap) > k:
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]


if __name__ == "__main__":
    kl = KthLargest(3, [4, 5, 8, 2])
    assert kl.add(3) == 4
    assert kl.add(5) == 5
    assert kl.add(10) == 5
    assert kl.add(9) == 8
    assert kl.add(4) == 8
    print("All test cases passed!")
