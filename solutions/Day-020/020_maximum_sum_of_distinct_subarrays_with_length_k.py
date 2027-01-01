"""
Problem: Maximum Sum of Distinct Subarrays With Length K (LeetCode #2461)
Difficulty: Medium
Topic: Arrays, Hash Set, Sliding Window

Given an integer array `nums` and an integer `k`, return the maximum sum among
all subarrays of length `k` whose elements are all distinct. If no such
subarray exists, return `0`.

Approach:
Slide a variable window `[left, right]` while a hash set tracks the elements
currently inside it. When `nums[right]` is already in the set, shrink from the
left until the duplicate is evicted. Once the window holds exactly `k`
distinct elements, record its running sum and drop the leftmost element so
the next step can consider the following window.

Time Complexity: O(n)
Space Complexity: O(k)
"""

from typing import List, Optional, Set


def maximum_subarray_sum(nums: List[int], k: int) -> int:
    """Hash-set sliding window. Time: O(n), Space: O(k)."""
    if k <= 0 or k > len(nums):
        return 0

    # O(k) space: the set never holds more than k distinct window elements
    window: Set[int] = set()
    window_sum = 0
    best: Optional[int] = None
    left = 0

    # O(n) amortized time: each index enters and leaves the window at most once
    for right, num in enumerate(nums):
        # O(1) average per lookup: evict from the left until `num` is unique
        while num in window:
            window.remove(nums[left])
            window_sum -= nums[left]
            left += 1

        window.add(num)
        window_sum += num

        if right - left + 1 == k:
            best = window_sum if best is None else max(best, window_sum)
            # Slide forward: drop the leftmost element to make room for the next
            window.remove(nums[left])
            window_sum -= nums[left]
            left += 1

    return best if best is not None else 0


if __name__ == "__main__":
    assert maximum_subarray_sum([1, 5, 4, 2, 9, 9, 9], 3) == 15
    assert maximum_subarray_sum([4, 4, 4], 3) == 0
    assert maximum_subarray_sum([1, 1, 1, 7, 8, 9], 3) == 24
    print("All test cases passed!")
