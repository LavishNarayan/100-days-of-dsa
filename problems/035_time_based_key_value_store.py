"""
Problem: Time Based Key-Value Store (LeetCode #981)
Difficulty: Medium
Topic: Binary Search, Hash Map, Design

Implement a key-value store supporting `set(key, value, timestamp)` with strictly
increasing timestamps and `get(key, timestamp)` returning the latest value at or
before `timestamp`.

Approach:
Store `(timestamp, value)` pairs per key in a list and binary search on `get`.

Time Complexity: O(1) for set, O(log n) for get
Space Complexity: O(n)
"""

from collections import defaultdict


class TimeMap:
    def __init__(self) -> None:
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        entries = self.store.get(key, [])
        left, right = 0, len(entries) - 1
        ans = ""
        while left <= right:
            mid = left + (right - left) // 2
            if entries[mid][0] <= timestamp:
                ans = entries[mid][1]
                left = mid + 1
            else:
                right = mid - 1
        return ans


if __name__ == "__main__":
    tm = TimeMap()
    tm.set("foo", "bar", 1)
    assert tm.get("foo", 1) == "bar"
    assert tm.get("foo", 3) == "bar"
    tm.set("foo", "bar2", 4)
    assert tm.get("foo", 4) == "bar2"
    assert tm.get("foo", 5) == "bar2"
    print("All test cases passed!")
