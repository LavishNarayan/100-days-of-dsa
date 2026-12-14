"""
Problem: Car Fleet (LeetCode #853)
Difficulty: Medium
Topic: Stack, Sorting

Given car positions, speeds, and a target distance on a single-lane road,
determine how many car fleets will arrive at the destination.

Approach:
Sort cars by starting position descending and compute arrival times. A car joins
the fleet ahead if its arrival time is <= the fleet's arrival time.

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

from typing import List


def car_fleet(target: int, position: List[int], speed: List[int]) -> int:
    cars = sorted(zip(position, speed), reverse=True)
    stack: List[float] = []

    for pos, spd in cars:
        time = (target - pos) / spd
        if not stack or time > stack[-1]:
            stack.append(time)
    return len(stack)


if __name__ == "__main__":
    assert car_fleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) == 3
    assert car_fleet(10, [3], [3]) == 1
    assert car_fleet(100, [0, 2, 4], [4, 2, 1]) == 1
    print("All test cases passed!")
