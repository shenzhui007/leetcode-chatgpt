from collections import deque
from typing import Optional


class Solution:
    def isCousins(self, root: Optional["TreeNode"], x: int, y: int) -> bool:
        queue = deque([(root, None)])
        while queue:
            parents = {}
            for _ in range(len(queue)):
                node, parent = queue.popleft()
                if node.val in (x, y):
                    parents[node.val] = parent
                if node.left:
                    queue.append((node.left, node))
                if node.right:
                    queue.append((node.right, node))
            if parents:
                return x in parents and y in parents and parents[x] is not parents[y]
        return False
