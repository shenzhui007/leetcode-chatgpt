from typing import Optional


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        maximum = 0
        stack = [(root, 1)]
        while stack:
            node, depth = stack.pop()
            maximum = max(maximum, depth)
            if node.left:
                stack.append((node.left, depth + 1))
            if node.right:
                stack.append((node.right, depth + 1))
        return maximum
