"""
Problem: Balanced Binary Tree (LeetCode #110)
Difficulty: Easy
Topic: Binary Tree, DFS

Determine if a binary tree is height-balanced (left and right subtree heights
differ by at most 1 for every node).

Approach:
Return subtree height bottom-up, propagating `-1` immediately if any subtree
is unbalanced.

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


def is_balanced(root: Optional[TreeNode]) -> bool:
    def check(node: Optional[TreeNode]) -> int:
        if not node:
            return 0
        lh = check(node.left)
        if lh == -1:
            return -1
        rh = check(node.right)
        if rh == -1 or abs(lh - rh) > 1:
            return -1
        return 1 + max(lh, rh)

    return check(root) != -1


if __name__ == "__main__":
    balanced = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert is_balanced(balanced) is True
    unbalanced = TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4))))
    assert is_balanced(unbalanced) is False
    print("All test cases passed!")
