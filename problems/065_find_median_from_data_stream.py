"""
Problem: Find Median from Data Stream (LeetCode #295)
Difficulty: Hard
Topic: Two Heaps, Design

Design a data structure supporting `add_num(num)` and `find_median()` over a
continuous integer stream.

Approach:
Balance two heaps: `small` (max-heap via negated values) for the lower half and
`large` (min-heap) for the upper half, keeping `len(small)` within 1 of `len(large)`.

Time Complexity: O(log n) for add_num, O(1) for find_median
Space Complexity: O(n)
"""

import heapq


class MedianFinder:
    def __init__(self) -> None:
        self.small: list[int] = []  # max-heap (negated)
        self.large: list[int] = []  # min-heap

    def add_num(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        if self.large and (-self.small[0] > self.large[0]):
            heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.small) > len(self.large) + 1:
            heapq.heappush(self.large, -heapq.heappop(self.small))
        elif len(self.large) > len(self.small) + 1:
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def find_median(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        if len(self.large) > len(self.small):
            return float(self.large[0])
        return (-self.small[0] + self.large[0]) / 2.0


if __name__ == "__main__":
    mf = MedianFinder()
    mf.add_num(1)
    mf.add_num(2)
    assert mf.find_median() == 1.5
    mf.add_num(3)
    assert mf.find_median() == 2.0
    print("All test cases passed!")
