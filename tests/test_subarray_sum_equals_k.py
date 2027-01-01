import importlib.util
import random
from pathlib import Path
from typing import List

import pytest

SOLUTION_PATH = (
    Path(__file__).resolve().parents[1]
    / "solutions"
    / "Day-021"
    / "021_subarray_sum_equals_k.py"
)
_SPEC = importlib.util.spec_from_file_location("lc560_solution", SOLUTION_PATH)
assert _SPEC is not None and _SPEC.loader is not None
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)

subarray_sum = _MODULE.subarray_sum
subarray_sum_brute = _MODULE.subarray_sum_brute


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        # Standard LeetCode examples
        ([1, 1, 1], 2, 2),
        ([1, 2, 3], 3, 2),
        # Standard mixed cases
        ([3, 4, 7, 2, -3, 1, 4, 2], 7, 4),
        ([1, 2, 1, 2, 1], 3, 4),
        ([1, 2, 3], 7, 0),
    ],
)
def test_standard_cases(nums: List[int], k: int, expected: int) -> None:
    assert subarray_sum_brute(nums, k) == expected
    assert subarray_sum(nums, k) == expected


@pytest.mark.parametrize("k", [0, 1, -1])
def test_empty_list(k: int) -> None:
    # No non-empty subarrays exist, so k = 0 must NOT count the empty prefix
    assert subarray_sum_brute([], k) == 0
    assert subarray_sum([], k) == 0


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        ([5], 5, 1),
        ([5], 0, 0),
        ([0], 0, 1),
        ([-5], -5, 1),
    ],
)
def test_single_element(nums: List[int], k: int, expected: int) -> None:
    assert subarray_sum_brute(nums, k) == expected
    assert subarray_sum(nums, k) == expected


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        # All zeros with k = 0: every one of n(n+1)/2 subarrays qualifies
        ([0, 0, 0, 0], 0, 10),
        # Repeated values produce repeated prefix sums
        ([2, 2, 2, 2], 4, 3),
        ([1, 1, 1, 1, 1], 1, 5),
        # Zeros padding a match multiply the count
        ([0, 3, 0], 3, 4),
    ],
)
def test_duplicates_and_zeros(nums: List[int], k: int, expected: int) -> None:
    assert subarray_sum_brute(nums, k) == expected
    assert subarray_sum(nums, k) == expected


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        # Cancelling pairs create zero-sum subarrays
        ([1, -1, 0], 0, 3),
        ([1, -1, 1, -1], 0, 4),
        # All-negative input with negative target
        ([-1, -1, -1], -2, 2),
        # Negative target in mixed input
        ([3, -5, 2, -1], -3, 1),
    ],
)
def test_negative_numbers(nums: List[int], k: int, expected: int) -> None:
    assert subarray_sum_brute(nums, k) == expected
    assert subarray_sum(nums, k) == expected


def test_boundary_constraints() -> None:
    n = 20_000  # max nums.length

    # Max length, all zeros, k = 0 -> n(n+1)/2 subarrays (stresses counting)
    assert subarray_sum([0] * n, 0) == n * (n + 1) // 2

    # Max length at max value: only the full array reaches 1000 * n
    assert subarray_sum([1000] * n, 1000 * n) == 1

    # Extreme targets |k| = 10^7: reachable by any 10,000-element window
    assert subarray_sum([1000] * n, 10**7) == n - 10_000 + 1
    assert subarray_sum([-1000] * n, -(10**7)) == n - 10_000 + 1

    # Target not a multiple of 1000 is unreachable even though |k| <= max sum
    assert subarray_sum([-1000] * n, -(10**7) + 1) == 0


def test_randomized_equivalence_with_brute_force() -> None:
    rng = random.Random(560)
    for _ in range(300):
        length = rng.randint(0, 40)
        nums = [rng.randint(-5, 5) for _ in range(length)]
        k = rng.randint(-8, 8)
        assert subarray_sum(nums, k) == subarray_sum_brute(nums, k)
