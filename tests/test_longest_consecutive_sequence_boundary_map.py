import importlib.util
import random
from pathlib import Path
from typing import List

import pytest

SOLUTION_PATH = (
    Path(__file__).resolve().parents[1]
    / "solutions"
    / "Day-022"
    / "022_longest_consecutive_sequence_boundary_map.py"
)
_SPEC = importlib.util.spec_from_file_location("lc128_boundary_solution", SOLUTION_PATH)
assert _SPEC is not None and _SPEC.loader is not None
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)

longest_consecutive = _MODULE.longest_consecutive


def _reference(nums: List[int]) -> int:
    """Sort-based reference implementation (O(n log n))."""
    values = sorted(set(nums))
    best = run = 0
    for i, v in enumerate(values):
        run = run + 1 if i and v == values[i - 1] + 1 else 1
        best = max(best, run)
    return best


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        # Standard LeetCode examples
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([1, 0, 1, 2], 3),
        # No consecutive values
        ([10, 20, 30], 1),
        # Sequence formed by merging two existing sequences
        ([1, 2, 4, 5, 3], 5),
    ],
)
def test_standard_cases(nums: List[int], expected: int) -> None:
    assert longest_consecutive(nums) == expected


def test_empty_array() -> None:
    assert longest_consecutive([]) == 0


@pytest.mark.parametrize("nums", [[7], [0], [-3]])
def test_single_element(nums: List[int]) -> None:
    assert longest_consecutive(nums) == 1


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([5, 5, 5, 5], 1),
        ([1, 2, 2, 3, 3, 4], 4),
        ([0, 0, 1, 1, 2, 2], 3),
        ([9, 1, 4, 7, 3, 1, 2, 2], 4),
    ],
)
def test_duplicates(nums: List[int], expected: int) -> None:
    assert longest_consecutive(nums) == expected


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([-1, -2, -3, -4], 4),
        ([-3, -1, -2, 0, 1], 5),
        ([-10, 10, -9, 9], 2),
        ([-1000000000, 1000000000], 1),
    ],
)
def test_negative_numbers(nums: List[int], expected: int) -> None:
    assert longest_consecutive(nums) == expected


def test_already_sorted_and_reversed() -> None:
    nums = list(range(-50, 50))
    assert longest_consecutive(nums) == 100
    assert longest_consecutive(nums[::-1]) == 100


def test_large_input() -> None:
    nums = list(range(100_000))
    random.Random(128).shuffle(nums)
    assert longest_consecutive(nums) == 100_000


def test_randomized_equivalence_with_reference() -> None:
    rng = random.Random(1280)
    for _ in range(300):
        nums = [rng.randint(-20, 20) for _ in range(rng.randint(0, 40))]
        assert longest_consecutive(nums) == _reference(nums)
