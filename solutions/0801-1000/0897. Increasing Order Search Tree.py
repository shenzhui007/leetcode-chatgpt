from typing import Optional


class Solution:
    def increasingBST(self, root: Optional["TreeNode"]) -> Optional["TreeNode"]:
        dummy = TreeNode(0)
        tail = dummy
        stack = []
        node = root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            node.left = None
            tail.right = node
            tail = node
            node = node.right
        tail.right = None
        return dummy.right
