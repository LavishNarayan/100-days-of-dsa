"""
Problem: Task Scheduler (LeetCode #621)
Difficulty: Medium
Topic: Greedy, Heap, Math

Given CPU tasks and a cooldown interval `n` between identical tasks, return the
minimum number of CPU intervals required to finish all tasks.

Approach:
The bottleneck is the most frequent task(s). Compute `(max_freq - 1) * (n + 1) + max_count`
and take the maximum with `len(tasks)`.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from collections import Counter
from typing import List


def least_interval(tasks: List[str], n: int) -> int:
    counts = Counter(tasks).values()
    max_freq = max(counts)
    max_count = sum(1 for c in counts if c == max_freq)
    frame_time = (max_freq - 1) * (n + 1) + max_count
    return max(len(tasks), frame_time)


if __name__ == "__main__":
    assert least_interval(["A", "A", "A", "B", "B", "B"], 2) == 8
    assert least_interval(["A", "A", "A", "B", "B", "B"], 0) == 6
    assert least_interval(["A", "C", "A", "B", "D", "B"], 1) == 6
    print("All test cases passed!")
