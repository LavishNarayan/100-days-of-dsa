"""
Problem: Course Schedule (LeetCode #207)
Difficulty: Medium
Topic: Graphs, Topological Sort (Kahn's Algorithm)

Determine if it is possible to finish `num_courses` given prerequisite pairs `[course, pre]`.

Approach:
Build a directed graph with in-degrees and run Kahn's BFS topological sort; all
courses can be finished iff every course is visited (no cycle).

Time Complexity: O(V + E)
Space Complexity: O(V + E)
"""

from collections import defaultdict, deque
from typing import List


def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    adj = defaultdict(list)
    indegree = [0] * num_courses
    for course, pre in prerequisites:
        adj[pre].append(course)
        indegree[course] += 1

    q = deque(i for i in range(num_courses) if indegree[i] == 0)
    completed = 0
    while q:
        node = q.popleft()
        completed += 1
        for nxt in adj[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                q.append(nxt)
    return completed == num_courses


if __name__ == "__main__":
    assert can_finish(2, [[1, 0]]) is True
    assert can_finish(2, [[1, 0], [0, 1]]) is False
    print("All test cases passed!")
