"""
Problem: Container With Most Water (LeetCode #11)
Difficulty: Medium
Topic: Two Pointers, Greedy

Find two vertical lines that together with the x-axis form a container holding
the maximum amount of water.

Approach:
Start pointers at both ends and greedily advance the shorter boundary inward.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def max_area(height: List[int]) -> int:
    left, right = 0, len(height) - 1
    best = 0

    while left < right:
        area = (right - left) * min(height[left], height[right])
        best = max(best, area)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best


if __name__ == "__main__":
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    print("All test cases passed!")
