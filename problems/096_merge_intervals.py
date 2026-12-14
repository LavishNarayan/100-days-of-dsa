"""
Problem: Merge Intervals (LeetCode #56)
Difficulty: Medium
Topic: Intervals, Sorting

Merge all overlapping intervals and return an array of non-overlapping intervals.

Approach:
Sort intervals by start time, then merge into the previous interval whenever
`start <= merged[-1][1]`.

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

from typing import List


def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    intervals.sort(key=lambda x: x[0])
    merged: List[List[int]] = [intervals[0]]

    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


if __name__ == "__main__":
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    print("All test cases passed!")
