"""
Problem: Cheapest Flights Within K Stops (LeetCode #787)
Difficulty: Medium
Topic: Graphs, Bellman-Ford

Find the cheapest flight price from `src` to `dst` with at most `k` stops, or `-1`.

Approach:
Run `k + 1` relaxation rounds of Bellman-Ford using a snapshot of the previous
round's distances so each round represents at most one additional flight leg.

Time Complexity: O(k * E)
Space Complexity: O(V)
"""

from typing import List


def find_cheapest_price(
    n: int, flights: List[List[int]], src: int, dst: int, k: int
) -> int:
    prices = [float("inf")] * n
    prices[src] = 0

    for _ in range(k + 1):
        updated = prices.copy()
        for u, v, cost in flights:
            if prices[u] != float("inf") and prices[u] + cost < updated[v]:
                updated[v] = prices[u] + cost
        prices = updated

    return -1 if prices[dst] == float("inf") else int(prices[dst])


if __name__ == "__main__":
    flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
    assert find_cheapest_price(4, flights, 0, 3, 1) == 700
    assert find_cheapest_price(4, flights, 0, 3, 2) == 400
    print("All test cases passed!")
