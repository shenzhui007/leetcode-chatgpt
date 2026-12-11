from typing import Optional


class Solution:
    def minCameraCover(self, root: Optional["TreeNode"]) -> int:
        if root is None:
            return 0
        order = [root]
        for node in order:
            if node.left:
                order.append(node.left)
            if node.right:
                order.append(node.right)

        # 0: needs camera; 1: camera here; 2: already covered.
        status = {None: 2}
        cameras = 0
        for node in reversed(order):
            left, right = status[node.left], status[node.right]
            if 0 in (left, right):
                status[node] = 1
                cameras += 1
            elif 1 in (left, right):
                status[node] = 2
            else:
                status[node] = 0
        return cameras + (status[root] == 0)
