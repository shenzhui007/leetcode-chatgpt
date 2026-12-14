from typing import Optional


class Solution:
    def sumRootToLeaf(self, root: Optional["TreeNode"]) -> int:
        total = 0
        stack = [(root, 0)]
        while stack:
            node, prefix = stack.pop()
            value = 2 * prefix + node.val
            if node.left is None and node.right is None:
                total += value
            if node.left:
                stack.append((node.left, value))
            if node.right:
                stack.append((node.right, value))
        return total
