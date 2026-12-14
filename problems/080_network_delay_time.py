"""
Problem: Network Delay Time (LeetCode #743)
Difficulty: Medium
Topic: Graphs, Dijkstra's Shortest Path

Given weighted directed edges `(u, v, w)`, find the time for a signal sent from
node `k` to reach all `n` nodes, or `-1` if any node is unreachable.

Approach:
Run Dijkstra's algorithm with a min-heap starting from `k` and return the
maximum shortest-path distance across all `n` nodes.

Time Complexity: O(E log V)
Space Complexity: O(V + E)
"""

import heapq
from collections import defaultdict
from typing import List


def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))

    heap = [(0, k)]
    dist = {}
    while heap:
        time, node = heapq.heappop(heap)
        if node in dist:
            continue
        dist[node] = time
        for nxt, weight in graph[node]:
            if nxt not in dist:
                heapq.heappush(heap, (time + weight, nxt))

    return max(dist.values()) if len(dist) == n else -1


if __name__ == "__main__":
    assert network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2) == 2
    assert network_delay_time([[1, 2, 1]], 2, 2) == -1
    print("All test cases passed!")
