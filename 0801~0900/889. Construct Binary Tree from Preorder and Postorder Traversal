from typing import List, Optional


class Solution:
    def constructFromPrePost(self, preorder: List[int], postorder: List[int]) -> Optional["TreeNode"]:
        position = {value: i for i, value in enumerate(postorder)}

        def build(pre, post, size):
            if size == 0:
                return None
            node = TreeNode(preorder[pre])
            if size > 1:
                left_size = position[preorder[pre + 1]] - post + 1
                node.left = build(pre + 1, post, left_size)
                node.right = build(pre + 1 + left_size, post + left_size, size - 1 - left_size)
            return node

        return build(0, 0, len(preorder))
