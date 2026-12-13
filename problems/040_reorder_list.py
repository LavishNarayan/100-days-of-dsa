"""
Problem: Reorder List (LeetCode #143)
Difficulty: Medium
Topic: Linked List, Two Pointers

Reorder `L0 -> L1 -> ... -> Ln` in-place to `L0 -> Ln -> L1 -> Ln-1 -> ...`.

Approach:
1. Find the middle using fast/slow pointers.
2. Reverse the second half of the list.
3. Merge the two halves alternating nodes.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, next_node: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next_node


def reorder_list(head: Optional[ListNode]) -> None:
    if not head or not head.next:
        return

    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    second = slow.next
    slow.next = None
    prev = None
    while second:
        nxt = second.next
        second.next = prev
        prev = second
        second = nxt

    first, second = head, prev
    while second:
        tmp1, tmp2 = first.next, second.next
        first.next = second
        second.next = tmp1
        first, second = tmp1, tmp2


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
    head = build_list([1, 2, 3, 4, 5])
    reorder_list(head)
    assert to_list(head) == [1, 5, 2, 4, 3]
    print("All test cases passed!")
