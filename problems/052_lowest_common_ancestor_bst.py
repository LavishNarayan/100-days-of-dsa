"""
Problem: Lowest Common Ancestor of a Binary Search Tree (LeetCode #235)
Difficulty: Medium
Topic: Binary Search Tree

Find the lowest common ancestor (LCA) of two nodes `p` and `q` in a BST.

Approach:
Walk down from the root: go left if both values are smaller, go right if both
are larger; the first split point is the LCA.

Time Complexity: O(h)
Space Complexity: O(1)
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


def lowest_common_ancestor(root: Optional[TreeNode], p: TreeNode, q: TreeNode) -> Optional[TreeNode]:
    curr = root
    while curr:
        if p.val < curr.val and q.val < curr.val:
            curr = curr.left
        elif p.val > curr.val and q.val > curr.val:
            curr = curr.right
        else:
            return curr
    return None


if __name__ == "__main__":
    n2 = TreeNode(2, TreeNode(0), TreeNode(4))
    n8 = TreeNode(8, TreeNode(7), TreeNode(9))
    root = TreeNode(6, n2, n8)
    assert lowest_common_ancestor(root, n2, n8).val == 6
    assert lowest_common_ancestor(root, n2, n2.right).val == 2
    print("All test cases passed!")
