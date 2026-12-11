from typing import Optional


class Solution:
    def isUnivalTree(self, root: Optional["TreeNode"]) -> bool:
        if root is None:
            return True
        value = root.val
        stack = [root]
        while stack:
            node = stack.pop()
            if node.val != value:
                return False
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        return True
