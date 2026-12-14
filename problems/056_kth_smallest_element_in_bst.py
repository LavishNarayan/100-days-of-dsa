"""
Problem: Kth Smallest Element in a BST (LeetCode #230)
Difficulty: Medium
Topic: Binary Search Tree, Inorder Traversal

Find the kth smallest value (1-indexed) in a Binary Search Tree.

Approach:
Perform iterative inorder traversal using a stack; the kth popped node is the answer.

Time Complexity: O(h + k)
Space Complexity: O(h)
"""

from typing import List, Optional


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


def kth_smallest(root: Optional[TreeNode], k: int) -> int:
    stack: List[TreeNode] = []
    curr = root

    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        k -= 1
        if k == 0:
            return curr.val
        curr = curr.right
    return -1


if __name__ == "__main__":
    root = TreeNode(3, TreeNode(1, None, TreeNode(2)), TreeNode(4))
    assert kth_smallest(root, 1) == 1
    assert kth_smallest(root, 3) == 3
    print("All test cases passed!")
