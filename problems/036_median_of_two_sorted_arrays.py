"""
Problem: Median of Two Sorted Arrays (LeetCode #4)
Difficulty: Hard
Topic: Binary Search, Divide and Conquer

Find the median of two sorted arrays in O(log(min(m, n))) time.

Approach:
Binary search the partition cut on the smaller array so that every element on
the left half of both arrays is <= every element on the right half.

Time Complexity: O(log(min(m, n)))
Space Complexity: O(1)
"""

from typing import List


def find_median_sorted_arrays(nums1: List[int], nums2: List[int]) -> float:
    a, b = (nums1, nums2) if len(nums1) <= len(nums2) else (nums2, nums1)
    m, n = len(a), len(b)
    half = (m + n + 1) // 2

    left, right = 0, m
    while left <= right:
        i = (left + right) // 2
        j = half - i

        a_left = a[i - 1] if i > 0 else float("-inf")
        a_right = a[i] if i < m else float("inf")
        b_left = b[j - 1] if j > 0 else float("-inf")
        b_right = b[j] if j < n else float("inf")

        if a_left <= b_right and b_left <= a_right:
            if (m + n) % 2 == 1:
                return float(max(a_left, b_left))
            return (max(a_left, b_left) + min(a_right, b_right)) / 2.0
        if a_left > b_right:
            right = i - 1
        else:
            left = i + 1
    return 0.0


if __name__ == "__main__":
    assert find_median_sorted_arrays([1, 3], [2]) == 2.0
    assert find_median_sorted_arrays([1, 2], [3, 4]) == 2.5
    print("All test cases passed!")
