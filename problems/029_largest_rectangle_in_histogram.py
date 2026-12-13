"""
Problem: Largest Rectangle in Histogram (LeetCode #84)
Difficulty: Hard
Topic: Monotonic Stack, Arrays

Find the area of the largest rectangle in a histogram given bar heights.

Approach:
Use a monotonic increasing stack storing `(start_index, height)`. When a shorter
bar appears, pop taller bars and calculate maximal rectangles spanning up to `i`.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List


def largest_rectangle_area(heights: List[int]) -> int:
    stack: List[tuple[int, int]] = []
    max_area = 0

    for i, h in enumerate(heights):
        start = i
        while stack and stack[-1][1] > h:
            idx, height = stack.pop()
            max_area = max(max_area, height * (i - idx))
            start = idx
        stack.append((start, h))

    n = len(heights)
    for idx, height in stack:
        max_area = max(max_area, height * (n - idx))
    return max_area


if __name__ == "__main__":
    assert largest_rectangle_area([2, 1, 5, 6, 2, 3]) == 10
    assert largest_rectangle_area([2, 4]) == 4
    print("All test cases passed!")
