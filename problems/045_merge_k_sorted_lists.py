"""
Problem: Merge k Sorted Lists (LeetCode #23)
Difficulty: Hard
Topic: Linked List, Heap

Merge `k` sorted linked lists into one sorted linked list.

Approach:
Push the head of each non-empty list into a min-heap keyed by `(node.val, idx, node)`,
repeatedly pop the smallest node, and push its `.next` if available.

Time Complexity: O(N log k), where N is total nodes
Space Complexity: O(k)
"""

import heapq
from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, next_node: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next_node


def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    heap = []
    for idx, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, idx, node))

    dummy = ListNode()
    tail = dummy
    while heap:
        _, idx, node = heapq.heappop(heap)
        tail.next = node
        tail = tail.next
        if node.next:
            heapq.heappush(heap, (node.next.val, idx, node.next))
    return dummy.next


def build_list(values: List[int]) -> Optional[ListNode]:
    dummy = ListNode()
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def to_list(head: Optional[ListNode]) -> List[int]:
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    merged = merge_k_lists([build_list([1, 4, 5]), build_list([1, 3, 4]), build_list([2, 6])])
    assert to_list(merged) == [1, 1, 2, 3, 4, 4, 5, 6]
    print("All test cases passed!")
