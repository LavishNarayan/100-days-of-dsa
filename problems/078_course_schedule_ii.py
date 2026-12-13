"""
Problem: Course Schedule II (LeetCode #210)
Difficulty: Medium
Topic: Graphs, Topological Sort

Return a valid ordering of courses to finish all `num_courses`, or `[]` if impossible.

Approach:
Use Kahn's algorithm with a queue of zero-indegree nodes to produce a topological ordering.

Time Complexity: O(V + E)
Space Complexity: O(V + E)
"""

from collections import defaultdict, deque
from typing import List


def find_order(num_courses: int, prerequisites: List[List[int]]) -> List[int]:
    adj = defaultdict(list)
    indegree = [0] * num_courses
    for course, pre in prerequisites:
        adj[pre].append(course)
        indegree[course] += 1

    q = deque(i for i in range(num_courses) if indegree[i] == 0)
    order: List[int] = []
    while q:
        node = q.popleft()
        order.append(node)
        for nxt in adj[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                q.append(nxt)
    return order if len(order) == num_courses else []


if __name__ == "__main__":
    order = find_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]])
    assert order[0] == 0 and order[-1] == 3 and len(order) == 4
    assert find_order(2, [[1, 0], [0, 1]]) == []
    print("All test cases passed!")
