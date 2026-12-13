"""
Problem: Daily Temperatures (LeetCode #739)
Difficulty: Medium
Topic: Monotonic Stack, Arrays

Given daily temperatures, return an array where `answer[i]` is the number of
days to wait after day `i` for a warmer temperature (or 0 if none).

Approach:
Maintain a monotonic decreasing stack of indices; when a warmer day arrives,
pop cooler days and compute the day difference.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List


def daily_temperatures(temperatures: List[int]) -> List[int]:
    result = [0] * len(temperatures)
    stack: List[int] = []

    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            prev_day = stack.pop()
            result[prev_day] = i - prev_day
        stack.append(i)
    return result


if __name__ == "__main__":
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    print("All test cases passed!")
