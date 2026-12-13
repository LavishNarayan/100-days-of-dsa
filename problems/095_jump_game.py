"""
Problem: Jump Game (LeetCode #55)
Difficulty: Medium
Topic: Greedy, Arrays

Each element `nums[i]` represents your maximum jump length at index `i`.
Return True if you can reach the last index.

Approach:
Track the farthest reachable index greedily; if `i > farthest`, return False.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def can_jump(nums: List[int]) -> bool:
    farthest = 0
    for i, step in enumerate(nums):
        if i > farthest:
            return False
        farthest = max(farthest, i + step)
    return True


if __name__ == "__main__":
    assert can_jump([2, 3, 1, 1, 4]) is True
    assert can_jump([3, 2, 1, 0, 4]) is False
    print("All test cases passed!")
