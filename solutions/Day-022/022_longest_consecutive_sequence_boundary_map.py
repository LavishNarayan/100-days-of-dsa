"""
Problem: Longest Consecutive Sequence (LeetCode #128) - Alternative Solution
Difficulty: Medium
Topic: Arrays, Hash Map

Given an unsorted array of integers `nums`, return the length of the longest
consecutive elements sequence in O(n) time.

Approach (alternative to the hash-set scan in Day-009):
Keep a hash map that stores the current sequence length only at the two
boundary values of every sequence. When a new number `n` arrives (and is not a
duplicate), the sequences ending at `n - 1` and starting at `n + 1` have their
lengths stored at those boundaries. Merging them gives a new length
`left + 1 + right`, which is written to the new left and right boundaries.
Interior values never need updating because they are never looked up again.

Time Complexity: O(n)  - one pass, O(1) average hash-map work per element
Space Complexity: O(n) - the map holds at most one entry per distinct value
"""

from typing import Dict, List


def longest_consecutive(nums: List[int]) -> int:
    """Boundary-length hash map. Time: O(n), Space: O(n)."""
    # O(n) space: value -> length of the sequence it bounds (only boundaries are accurate)
    lengths: Dict[int, int] = {}
    best = 0

    # O(n) time: each element is processed once with O(1) average lookups
    for num in nums:
        if num in lengths:  # duplicate: already merged, skip
            continue

        left = lengths.get(num - 1, 0)   # length of the sequence ending at num - 1
        right = lengths.get(num + 1, 0)  # length of the sequence starting at num + 1
        total = left + 1 + right

        lengths[num] = total
        lengths[num - left] = total    # new left boundary
        lengths[num + right] = total   # new right boundary
        best = max(best, total)

    return best


if __name__ == "__main__":
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert longest_consecutive([]) == 0
    print("All test cases passed!")
