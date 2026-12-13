"""
Problem: Climbing Stairs (LeetCode #70)
Difficulty: Easy
Topic: Dynamic Programming (1D)

Count distinct ways to climb `n` stairs taking 1 or 2 steps at a time.

Approach:
Fibonacci recurrence `dp[i] = dp[i-1] + dp[i-2]` optimized to O(1) space.

Time Complexity: O(n)
Space Complexity: O(1)
"""


def climb_stairs(n: int) -> int:
    if n <= 2:
        return n
    prev2, prev1 = 1, 2
    for _ in range(3, n + 1):
        prev2, prev1 = prev1, prev2 + prev1
    return prev1


if __name__ == "__main__":
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(5) == 8
    print("All test cases passed!")
