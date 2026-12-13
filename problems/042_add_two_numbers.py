"""
Problem: Add Two Numbers (LeetCode #2)
Difficulty: Medium
Topic: Linked List, Math

Add two non-negative integers represented as reverse-ordered linked lists.

Approach:
Traverse both lists simultaneously, tracking digit sum and carry until both lists
and carry are exhausted.

Time Complexity: O(max(n, m))
Space Complexity: O(max(n, m))
"""

from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, next_node: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next_node


def add_two_numbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode()
    curr = dummy
    carry = 0

    while l1 or l2 or carry:
        v1 = l1.val if l1 else 0
        v2 = l2.val if l2 else 0
        carry, digit = divmod(v1 + v2 + carry, 10)
        curr.next = ListNode(digit)
        curr = curr.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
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
    res = add_two_numbers(build_list([2, 4, 3]), build_list([5, 6, 4]))
    assert to_list(res) == [7, 0, 8]
    print("All test cases passed!")
