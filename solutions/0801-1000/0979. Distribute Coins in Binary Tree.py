from typing import Optional


class Solution:
    def distributeCoins(self, root: Optional["TreeNode"]) -> int:
        moves = 0

        def surplus(node):
            nonlocal moves
            if node is None:
                return 0
            left = surplus(node.left)
            right = surplus(node.right)
            moves += abs(left) + abs(right)
            return node.val - 1 + left + right

        surplus(root)
        return moves
