import importlib.util
import random
from pathlib import Path
from typing import List

import pytest

SOLUTION_PATH = (
    Path(__file__).resolve().parents[1]
    / "solutions"
    / "Day-019"
    / "019_shortest_subarray_with_sum_at_least_k.py"
)
_SPEC = importlib.util.spec_from_file_location("lc862_solution", SOLUTION_PATH)
assert _SPEC is not None and _SPEC.loader is not None
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)

shortest_subarray = _MODULE.shortest_subarray
shortest_subarray_brute = _MODULE.shortest_subarray_brute


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        # Standard LeetCode examples
        ([1], 1, 1),
        ([1, 2], 4, -1),
        ([2, -1, 2], 3, 3),
        ([84, -37, 32, 40, 95], 167, 3),
        ([48, 99, 37, 4, -31], 140, 2),
        ([17, 85, 93, -45, -21], 150, 2),
        # k = 1 and single-element windows
        ([0, 0, 1, 0], 1, 1),
        ([-5, -2, 3, -1], 1, 1),
        ([0], 1, -1),
        # Full-array window required (answer == len(nums))
        ([2, 2, 2, 2], 8, 4),
        ([3, -1, 4, -2, 5], 9, 5),
        # Strictly increasing arrays (positive and mixed-sign)
        ([1, 2, 3, 4, 5], 9, 2),
        ([-6, -3, 0, 4, 8], 11, 2),
        # Strictly decreasing arrays (positive and mixed-sign)
        ([9, 7, 5, 3, 1], 15, 2),
        ([8, 5, 1, -2, -6], 13, 2),
        # Duplicate values and zeros
        ([5, 5, 5, 5], 10, 2),
        ([4, -2, 4, -2, 4], 6, 3),
        ([0, 0, 0, 0], 1, -1),
        # Negative numbers (all-negative and deep valleys)
        ([-3, -1, -4, -2], 1, -1),
        ([-10, 5, -2, 8, -1, 6], 11, 3),
        ([10, -20, 8, 9, -5, 12], 17, 2),
    ],
)
def test_standard_and_edge_cases(nums: List[int], k: int, expected: int) -> None:
    assert shortest_subarray_brute(nums, k) == expected
    assert shortest_subarray(nums, k) == expected


def test_randomized_equivalence_with_brute_force() -> None:
    rng = random.Random(862)
    for _ in range(50):
        length = rng.randint(1, 60)
        nums = [rng.randint(-25, 35) for _ in range(length)]
        k = rng.randint(1, 120)
        assert shortest_subarray(nums, k) == shortest_subarray_brute(nums, k)


def test_large_10000_element_stress_inputs() -> None:
    # 10,000-element mixed array with an embedded optimal window of length 4
    nums = [1, -1] * 2500 + [40, -10, 35, 45] + [1, -1] * 2498
    assert len(nums) == 10_000
    k = 105
    assert shortest_subarray(nums, k) == 4
    assert shortest_subarray_brute(nums, k) == 4

    # 10,000-element full-window and unreachable cases exercising O(n) worst-case bounds
    all_ones = [1] * 10_000
    assert shortest_subarray(all_ones, 10_000) == 10_000
    assert shortest_subarray(all_ones, 1) == 1

    oscillating = [2, -2] * 5_000
    assert shortest_subarray(oscillating, 5) == -1
