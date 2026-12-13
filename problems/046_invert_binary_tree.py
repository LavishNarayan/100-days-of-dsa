"""
Problem: Invert Binary Tree (LeetCode #226)
Difficulty: Easy
Topic: Binary Tree, DFS

Invert a binary tree by swapping the left and right children of every node.

Approach:
Recursively swap left and right subtrees at each node.

Time Complexity: O(n)
Space Complexity: O(h), where h is tree height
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


def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if not root:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


if __name__ == "__main__":
    tree = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(7, TreeNode(6), TreeNode(9)))
    inv = invert_tree(tree)
    assert inv.left.val == 7 and inv.right.val == 2
    assert inv.left.left.val == 9 and inv.right.right.val == 1
    print("All test cases passed!")
