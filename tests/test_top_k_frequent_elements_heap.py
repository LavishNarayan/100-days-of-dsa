import importlib.util
import random
from collections import Counter
from pathlib import Path
from typing import List

import pytest

SOLUTION_PATH = (
    Path(__file__).resolve().parents[1]
    / "solutions"
    / "Day-023"
    / "023_top_k_frequent_elements_heap.py"
)
_SPEC = importlib.util.spec_from_file_location("lc347_heap_solution", SOLUTION_PATH)
assert _SPEC is not None and _SPEC.loader is not None
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)

top_k_frequent = _MODULE.top_k_frequent


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        # Standard LeetCode examples
        ([1, 1, 1, 2, 2, 3], 2, {1, 2}),
        ([1], 1, {1}),
        # Standard mixed cases
        ([4, 4, 4, 5, 5, 6, 6, 6, 6], 1, {6}),
        ([4, 4, 4, 5, 5, 6, 6, 6, 6], 2, {6, 4}),
    ],
)
def test_standard_cases(nums: List[int], k: int, expected: set) -> None:
    assert set(top_k_frequent(nums, k)) == expected
    assert len(top_k_frequent(nums, k)) == k


def test_empty_array() -> None:
    assert top_k_frequent([], 1) == []
    assert top_k_frequent([], 0) == []


@pytest.mark.parametrize("nums", [[9], [0], [-4]])
def test_single_element(nums: List[int]) -> None:
    assert top_k_frequent(nums, 1) == nums


def test_duplicates_and_k_equals_distinct_count() -> None:
    nums = [3, 3, 3, 3, 3]
    assert top_k_frequent(nums, 1) == [3]
    assert set(top_k_frequent([1, 2, 2, 3, 3, 3], 3)) == {1, 2, 3}


def test_negative_numbers() -> None:
    assert set(top_k_frequent([-1, -1, -2, -2, -2, 3], 2)) == {-1, -2}
    assert top_k_frequent([-5, -5, -5, 0, 0, 7], 1) == [-5]


def test_already_sorted_and_reversed() -> None:
    nums = [1, 1, 1, 2, 2, 3]
    assert set(top_k_frequent(nums, 2)) == {1, 2}
    assert set(top_k_frequent(nums[::-1], 2)) == {1, 2}


def test_invalid_k_returns_empty() -> None:
    assert top_k_frequent([1, 2, 3], 0) == []
    assert top_k_frequent([1, 2, 3], -1) == []


def test_large_input() -> None:
    nums = [i % 1000 for i in range(100_000)] + [7] * 500
    assert top_k_frequent(nums, 1) == [7]


def test_randomized_frequencies_match_reference() -> None:
    rng = random.Random(347)
    for _ in range(300):
        nums = [rng.randint(-10, 10) for _ in range(rng.randint(1, 60))]
        counts = Counter(nums)
        k = rng.randint(1, len(counts))
        result = top_k_frequent(nums, k)
        assert len(result) == k and len(set(result)) == k
        # Ties may be broken arbitrarily, so compare the multiset of frequencies
        assert sorted(counts[v] for v in result) == sorted(counts.values(), reverse=True)[:k][::-1]
