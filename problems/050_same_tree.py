"""
Problem: Same Tree (LeetCode #100)
Difficulty: Easy
Topic: Binary Tree, DFS

Check if two binary trees are structurally identical with matching node values.

Approach:
Recursively compare node presence, values, and both left and right subtrees.

Time Complexity: O(n)
Space Complexity: O(h)
"""

from typing import Optional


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


def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    if not p and not q:
        return True
    if not p or not q or p.val != q.val:
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


if __name__ == "__main__":
    t1 = TreeNode(1, TreeNode(2), TreeNode(3))
    t2 = TreeNode(1, TreeNode(2), TreeNode(3))
    t3 = TreeNode(1, TreeNode(3), TreeNode(2))
    assert is_same_tree(t1, t2) is True
    assert is_same_tree(t1, t3) is False
    print("All test cases passed!")
