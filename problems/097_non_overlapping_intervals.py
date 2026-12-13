"""
Problem: Non-overlapping Intervals (LeetCode #435)
Difficulty: Medium
Topic: Intervals, Greedy

Return the minimum number of intervals to remove so the remaining intervals do
not overlap.

Approach:
Sort intervals by end time; greedily keep intervals with the earliest finish
time and count any overlapping interval as removed.

Time Complexity: O(n log n)
Space Complexity: O(1) auxiliary
"""

from typing import List


def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    intervals.sort(key=lambda x: x[1])
    removals = 0
    prev_end = intervals[0][1]

    for start, end in intervals[1:]:
        if start < prev_end:
            removals += 1
        else:
            prev_end = end
    return removals


if __name__ == "__main__":
    assert erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    assert erase_overlap_intervals([[1, 2], [1, 2], [1, 2]]) == 2
    assert erase_overlap_intervals([[1, 2], [2, 3]]) == 0
    print("All test cases passed!")
