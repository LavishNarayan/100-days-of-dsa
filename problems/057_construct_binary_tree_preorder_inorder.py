"""
Problem: Construct Binary Tree from Preorder and Inorder Traversal (LeetCode #105)
Difficulty: Medium
Topic: Binary Tree, Divide and Conquer, Hash Map

Reconstruct a binary tree given its preorder and inorder traversal arrays.

Approach:
Map inorder values to indices for O(1) root lookup, then recursively build left
and right subtrees using index bounds.

Time Complexity: O(n)
Space Complexity: O(n)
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


def build_tree(preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
    inorder_idx = {val: i for i, val in enumerate(inorder)}
    pre_ptr = 0

    def helper(left: int, right: int) -> Optional[TreeNode]:
        nonlocal pre_ptr
        if left > right:
            return None
        root_val = preorder[pre_ptr]
        pre_ptr += 1
        root = TreeNode(root_val)
        mid = inorder_idx[root_val]
        root.left = helper(left, mid - 1)
        root.right = helper(mid + 1, right)
        return root

    return helper(0, len(inorder) - 1)


if __name__ == "__main__":
    root = build_tree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    assert root.val == 3 and root.left.val == 9 and root.right.val == 20
    assert root.right.left.val == 15 and root.right.right.val == 7
    print("All test cases passed!")
