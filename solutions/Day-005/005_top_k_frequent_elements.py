"""
Problem: Top K Frequent Elements (LeetCode #347)
Difficulty: Medium
Topic: Arrays, Bucket Sort, Hash Map

Given an integer array `nums` and an integer `k`, return the `k` most frequent elements.

Approach:
Count frequencies, place numbers into frequency buckets (index = frequency),
and collect from the highest frequency bucket downwards.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from collections import Counter
from typing import List


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    counts = Counter(nums)
    buckets: List[List[int]] = [[] for _ in range(len(nums) + 1)]
    for num, freq in counts.items():
        buckets[freq].append(num)

    result: List[int] = []
    for freq in range(len(buckets) - 1, 0, -1):
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:
                return result
    return result


if __name__ == "__main__":
    assert set(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == {1, 2}
    assert top_k_frequent([1], 1) == [1]
    print("All test cases passed!")
