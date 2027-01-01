import importlib.util
import random
from pathlib import Path
from typing import List

import pytest

SOLUTION_PATH = (
    Path(__file__).resolve().parents[1]
    / "solutions"
    / "Day-020"
    / "020_maximum_sum_of_distinct_subarrays_with_length_k.py"
)
_SPEC = importlib.util.spec_from_file_location("lc2461_solution", SOLUTION_PATH)
assert _SPEC is not None and _SPEC.loader is not None
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)

maximum_subarray_sum = _MODULE.maximum_subarray_sum


def _brute_force(nums: List[int], k: int) -> int:
    """Reference O(n * k) check of every length-k window."""
    sums = [
        sum(nums[i : i + k])
        for i in range(len(nums) - k + 1)
        if k > 0 and len(set(nums[i : i + k])) == k
    ]
    return max(sums) if sums else 0


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        # Standard LeetCode examples
        ([1, 5, 4, 2, 9, 9, 9], 3, 15),
        ([4, 4, 4], 3, 0),
        # Standard mixed cases
        ([1, 1, 1, 7, 8, 9], 3, 24),
        ([9, 9, 1, 2, 9], 3, 12),
        ([3, 2, 7, 1, 8], 5, 21),
    ],
)
def test_standard_cases(nums: List[int], k: int, expected: int) -> None:
    assert maximum_subarray_sum(nums, k) == expected


@pytest.mark.parametrize("k", [0, 1, 3])
def test_empty_list(k: int) -> None:
    assert maximum_subarray_sum([], k) == 0


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        ([7], 1, 7),
        ([7], 2, 0),
        ([-7], 1, -7),
    ],
)
def test_single_element(nums: List[int], k: int, expected: int) -> None:
    assert maximum_subarray_sum(nums, k) == expected


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        # Every window contains a duplicate
        ([2, 2, 2, 2], 2, 0),
        ([1, 2, 1, 2], 3, 0),
        # Duplicates force the window to restart
        ([1, 2, 1, 2], 2, 3),
        ([5, 5, 5, 5, 1], 2, 6),
        ([1, 2, 3, 1, 4, 5], 3, 10),
        # k = 1: every single element is trivially distinct
        ([3, 3, 8, 8, 1], 1, 8),
    ],
)
def test_duplicates(nums: List[int], k: int, expected: int) -> None:
    assert maximum_subarray_sum(nums, k) == expected


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        # All-negative: best valid window can itself be negative
        ([-1, -2, -3], 2, -3),
        ([-5, 3, -5, 2], 2, -2),
        # Mixed signs
        ([-3, 4, -1, 2], 3, 5),
        ([3, -1, 3, -1], 2, 2),
        # Negative duplicates only -> no valid window
        ([-1, -1], 2, 0),
    ],
)
def test_negative_numbers(nums: List[int], k: int, expected: int) -> None:
    assert maximum_subarray_sum(nums, k) == expected


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        ([1, 2, 3, 4, 5], 2, 9),
        ([1, 2, 3, 4, 5], 5, 15),
        ([-4, -2, 0, 3, 7], 3, 10),
        # Sorted with adjacent duplicates
        ([1, 1, 2, 2, 3, 3], 2, 5),
    ],
)
def test_already_sorted_input(nums: List[int], k: int, expected: int) -> None:
    assert maximum_subarray_sum(nums, k) == expected


def test_k_out_of_range_returns_zero() -> None:
    assert maximum_subarray_sum([1, 2, 3], 4) == 0
    assert maximum_subarray_sum([1, 2, 3], 0) == 0
    assert maximum_subarray_sum([1, 2, 3], -1) == 0


def test_randomized_equivalence_with_brute_force() -> None:
    rng = random.Random(2461)
    for _ in range(300):
        length = rng.randint(0, 40)
        nums = [rng.randint(-10, 10) for _ in range(length)]
        k = rng.randint(1, 8)
        assert maximum_subarray_sum(nums, k) == _brute_force(nums, k)
