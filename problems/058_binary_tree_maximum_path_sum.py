"""
Problem: Binary Tree Maximum Path Sum (LeetCode #124)
Difficulty: Hard
Topic: Binary Tree, DFS, DP on Trees

Find the maximum path sum between any two nodes in a non-empty binary tree.

Approach:
For each node via postorder DFS, compute max gain from left and right (clamped
at 0), update global max with `node.val + left_gain + right_gain`, and return
`node.val + max(left_gain, right_gain)` to its parent.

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


def max_path_sum(root: Optional[TreeNode]) -> int:
    best = float("-inf")

    def gain(node: Optional[TreeNode]) -> int:
        nonlocal best
        if not node:
            return 0
        left_gain = max(gain(node.left), 0)
        right_gain = max(gain(node.right), 0)
        best = max(best, node.val + left_gain + right_gain)
        return node.val + max(left_gain, right_gain)

    gain(root)
    return int(best)


if __name__ == "__main__":
    root = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert max_path_sum(root) == 42
    print("All test cases passed!")
