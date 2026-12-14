"""
Problem: Kth Largest Element in an Array (LeetCode #215)
Difficulty: Medium
Topic: Heap / Priority Queue

Find the kth largest element in an unsorted integer array.

Approach:
Maintain a min-heap of size `k` while scanning the array; the heap root holds
the kth largest element.

Time Complexity: O(n log k)
Space Complexity: O(k)
"""

import heapq
from typing import List


def find_kth_largest(nums: List[int], k: int) -> int:
    heap = nums[:k]
    heapq.heapify(heap)
    for num in nums[k:]:
        if num > heap[0]:
            heapq.heapreplace(heap, num)
    return heap[0]


if __name__ == "__main__":
    assert find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    print("All test cases passed!")
