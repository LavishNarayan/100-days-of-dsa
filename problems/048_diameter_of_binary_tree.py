"""
Problem: Diameter of Binary Tree (LeetCode #543)
Difficulty: Easy
Topic: Binary Tree, DFS

Return the length (in edges) of the longest path between any two nodes in a tree.

Approach:
Compute subtree heights bottom-up via DFS while updating global diameter with
`left_height + right_height`.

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


def diameter_of_binary_tree(root: Optional[TreeNode]) -> int:
    diameter = 0

    def height(node: Optional[TreeNode]) -> int:
        nonlocal diameter
        if not node:
            return 0
        lh = height(node.left)
        rh = height(node.right)
        diameter = max(diameter, lh + rh)
        return 1 + max(lh, rh)

    height(root)
    return diameter


if __name__ == "__main__":
    root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
    assert diameter_of_binary_tree(root) == 3
    print("All test cases passed!")
