"""
Problem: Remove Nth Node From End of List (LeetCode #19)
Difficulty: Medium
Topic: Linked List, Two Pointers

Remove the nth node from the end of a singly linked list in one pass.

Approach:
Advance `fast` by `n` steps ahead of `slow` starting from a dummy node, then move
both until `fast` reaches the end so `slow` sits right before the target node.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, next_node: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next_node


def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    slow = fast = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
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
    assert to_list(remove_nth_from_end(build_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert to_list(remove_nth_from_end(build_list([1]), 1)) == []
    print("All test cases passed!")
