from typing import Optional


class Solution:
    def insertIntoMaxTree(self, root: Optional["TreeNode"], val: int) -> Optional["TreeNode"]:
        if root is None or val > root.val:
            return TreeNode(val, root)
        node = root
        while node.right and node.right.val > val:
            node = node.right
        node.right = TreeNode(val, node.right)
        return root
