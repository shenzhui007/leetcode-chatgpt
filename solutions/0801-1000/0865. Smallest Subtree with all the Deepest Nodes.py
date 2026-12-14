from typing import Optional


class Solution:
    def subtreeWithAllDeepest(self, root: Optional["TreeNode"]) -> Optional["TreeNode"]:
        def dfs(node):
            if node is None:
                return 0, None
            left_height, left_root = dfs(node.left)
            right_height, right_root = dfs(node.right)
            if left_height == right_height:
                return left_height + 1, node
            if left_height > right_height:
                return left_height + 1, left_root
            return right_height + 1, right_root

        return dfs(root)[1]
