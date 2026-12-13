"""
Problem: Redundant Connection (LeetCode #684)
Difficulty: Medium
Topic: Graphs, Union-Find (Disjoint Set Union)

In an undirected graph that started as a tree of `n` nodes with one extra edge
added, return the edge that creates the cycle.

Approach:
Use Disjoint Set Union (Union-Find) with path compression and union by rank;
the first edge connecting two already-connected nodes is the redundant edge.

Time Complexity: O(n * alpha(n))
Space Complexity: O(n)
"""

from typing import List


def find_redundant_connection(edges: List[List[int]]) -> List[int]:
    n = len(edges)
    parent = list(range(n + 1))
    rank = [1] * (n + 1)

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(u: int, v: int) -> bool:
        pu, pv = find(u), find(v)
        if pu == pv:
            return False
        if rank[pu] < rank[pv]:
            pu, pv = pv, pu
        parent[pv] = pu
        rank[pu] += rank[pv]
        return True

    for u, v in edges:
        if not union(u, v):
            return [u, v]
    return []


if __name__ == "__main__":
    assert find_redundant_connection([[1, 2], [1, 3], [2, 3]]) == [2, 3]
    assert find_redundant_connection([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]) == [1, 4]
    print("All test cases passed!")
