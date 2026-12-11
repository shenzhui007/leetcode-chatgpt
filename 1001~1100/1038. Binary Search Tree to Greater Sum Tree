from typing import Optional


class Solution:
    def bstToGst(self, root: Optional["TreeNode"]) -> Optional["TreeNode"]:
        stack = []
        node = root
        total = 0
        while stack or node:
            while node:
                stack.append(node)
                node = node.right
            node = stack.pop()
            total += node.val
            node.val = total
            node = node.left
        return root
