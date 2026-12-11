from typing import Optional


class Solution:
    def maxAncestorDiff(self, root: Optional["TreeNode"]) -> int:
        best = 0
        stack = [(root, root.val, root.val)]
        while stack:
            node, low, high = stack.pop()
            low = min(low, node.val)
            high = max(high, node.val)
            best = max(best, high-low)
            if node.left:
                stack.append((node.left, low, high))
            if node.right:
                stack.append((node.right, low, high))
        return best
