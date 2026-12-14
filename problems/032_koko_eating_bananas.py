"""
Problem: Koko Eating Bananas (LeetCode #875)
Difficulty: Medium
Topic: Binary Search on Answer

Find the minimum integer eating speed `k` so Koko can eat all banana piles
within `h` hours.

Approach:
Binary search on the speed range `[1, max(piles)]`, verifying if total ceiling
hours at speed `mid` is `<= h`.

Time Complexity: O(n log(max(piles)))
Space Complexity: O(1)
"""

import math
from typing import List


def min_eating_speed(piles: List[int], h: int) -> int:
    left, right = 1, max(piles)
    ans = right

    while left <= right:
        mid = left + (right - left) // 2
        hours = sum(math.ceil(pile / mid) for pile in piles)
        if hours <= h:
            ans = mid
            right = mid - 1
        else:
            left = mid + 1
    return ans


if __name__ == "__main__":
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23
    print("All test cases passed!")
