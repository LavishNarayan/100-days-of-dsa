"""
Problem: Subtree of Another Tree (LeetCode #572)
Difficulty: Easy
Topic: Binary Tree, DFS

Return True if `sub_root` is a subtree of `root` with identical structure and node values.

Approach:
At every node in `root`, check if the subtree rooted there matches `sub_root`.

Time Complexity: O(n * m)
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


def is_same(a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
    if not a and not b:
        return True
    if not a or not b or a.val != b.val:
        return False
    return is_same(a.left, b.left) and is_same(a.right, b.right)


def is_subtree(root: Optional[TreeNode], sub_root: Optional[TreeNode]) -> bool:
    if not sub_root:
        return True
    if not root:
        return False
    if is_same(root, sub_root):
        return True
    return is_subtree(root.left, sub_root) or is_subtree(root.right, sub_root)


if __name__ == "__main__":
    root = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2)), TreeNode(5))
    sub = TreeNode(4, TreeNode(1), TreeNode(2))
    assert is_subtree(root, sub) is True
    assert is_subtree(root, TreeNode(4, TreeNode(1), TreeNode(9))) is False
    print("All test cases passed!")
