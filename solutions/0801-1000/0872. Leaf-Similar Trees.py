from typing import Optional


class Solution:
    def leafSimilar(self, root1: Optional["TreeNode"], root2: Optional["TreeNode"]) -> bool:
        def leaves(node):
            if node is None:
                return
            if node.left is None and node.right is None:
                yield node.val
            else:
                yield from leaves(node.left)
                yield from leaves(node.right)

        return list(leaves(root1)) == list(leaves(root2))
