"""
Problem: 3Sum (LeetCode #15)
Difficulty: Medium
Topic: Two Pointers, Sorting

Return all unique triplets `[nums[i], nums[j], nums[k]]` whose sum is 0.

Approach:
Sort the array, iterate over each anchor element (skipping duplicates), and use
two pointers to find complementary pairs.

Time Complexity: O(n^2)
Space Complexity: O(1) auxiliary (excluding output)
"""

from typing import List


def three_sum(nums: List[int]) -> List[List[int]]:
    nums.sort()
    result: List[List[int]] = []

    for i, val in enumerate(nums):
        if val > 0:
            break
        if i > 0 and val == nums[i - 1]:
            continue

        left, right = i + 1, len(nums) - 1
        while left < right:
            total = val + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([val, nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
    return result


if __name__ == "__main__":
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 1, 1]) == []
    assert three_sum([0, 0, 0]) == [[0, 0, 0]]
    print("All test cases passed!")
