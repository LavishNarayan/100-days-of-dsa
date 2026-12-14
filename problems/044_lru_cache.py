"""
Problem: LRU Cache (LeetCode #146)
Difficulty: Medium
Topic: Linked List, Hash Map, Design

Implement a Least Recently Used (LRU) cache with O(1) `get` and `put` operations.

Approach:
Combine a hash map with an `OrderedDict` (doubly linked list) to move accessed
entries to the most-recent end and evict from the least-recent end.

Time Complexity: O(1) for both get and put
Space Complexity: O(capacity)
"""

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.cache: OrderedDict[int, int] = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


if __name__ == "__main__":
    lru = LRUCache(2)
    lru.put(1, 1)
    lru.put(2, 2)
    assert lru.get(1) == 1
    lru.put(3, 3)
    assert lru.get(2) == -1
    lru.put(4, 4)
    assert lru.get(1) == -1
    assert lru.get(3) == 3
    assert lru.get(4) == 4
    print("All test cases passed!")
