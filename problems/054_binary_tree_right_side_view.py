"""
Problem: Binary Tree Right Side View (LeetCode #199)
Difficulty: Medium
Topic: Binary Tree, BFS

Return the values of the nodes visible when looking at a binary tree from the right side.

Approach:
Run BFS level by level and record the last node's value at each level.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from collections import deque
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


def right_side_view(root: Optional[TreeNode]) -> List[int]:
    if not root:
        return []
    view: List[int] = []
    q = deque([root])
    while q:
        level_size = len(q)
        for i in range(level_size):
            node = q.popleft()
            if i == level_size - 1:
                view.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
    return view


if __name__ == "__main__":
    root = TreeNode(1, TreeNode(2, None, TreeNode(5)), TreeNode(3, None, TreeNode(4)))
    assert right_side_view(root) == [1, 3, 4]
    print("All test cases passed!")
