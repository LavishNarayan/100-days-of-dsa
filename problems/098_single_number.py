"""
Problem: Single Number (LeetCode #136)
Difficulty: Easy
Topic: Bit Manipulation

Every element appears twice except for one. Find that single element in O(n)
time and O(1) space.

Approach:
XOR all elements together; pairs cancel (`x ^ x == 0`) leaving the unique number.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def single_number(nums: List[int]) -> int:
    ans = 0
    for num in nums:
        ans ^= num
    return ans


if __name__ == "__main__":
    assert single_number([2, 2, 1]) == 1
    assert single_number([4, 1, 2, 1, 2]) == 4
    print("All test cases passed!")
