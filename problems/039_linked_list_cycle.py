"""
Problem: Linked List Cycle (LeetCode #141)
Difficulty: Easy
Topic: Linked List, Fast and Slow Pointers

Determine if a singly linked list contains a cycle.

Approach:
Floyd's Tortoise and Hare algorithm advances `slow` by 1 and `fast` by 2; if
they meet, a cycle exists.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next_node: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next_node


def has_cycle(head: Optional[ListNode]) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


if __name__ == "__main__":
    a, b, c = ListNode(3), ListNode(2), ListNode(0)
    a.next, b.next, c.next = b, c, b
    assert has_cycle(a) is True
    x = ListNode(1, ListNode(2))
    assert has_cycle(x) is False
    print("All test cases passed!")
