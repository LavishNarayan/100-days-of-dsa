"""
Problem: Min Cost Climbing Stairs (LeetCode #746)
Difficulty: Easy
Topic: Dynamic Programming (1D)

Given step costs `cost`, find the minimum cost to reach the top of the floor
starting from index 0 or 1 and moving 1 or 2 steps at a time.

Approach:
Track the minimum cost to reach the previous two steps iteratively in O(1) space.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def min_cost_climbing_stairs(cost: List[int]) -> int:
    prev2, prev1 = 0, 0
    for i in range(2, len(cost) + 1):
        curr = min(prev1 + cost[i - 1], prev2 + cost[i - 2])
        prev2, prev1 = prev1, curr
    return prev1


if __name__ == "__main__":
    assert min_cost_climbing_stairs([10, 15, 20]) == 15
    assert min_cost_climbing_stairs([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]) == 6
    print("All test cases passed!")
