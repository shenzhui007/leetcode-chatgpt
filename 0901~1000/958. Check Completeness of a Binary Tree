from collections import deque
from typing import Optional


class Solution:
    def isCompleteTree(self, root: Optional["TreeNode"]) -> bool:
        queue = deque([root])
        gap = False
        while queue:
            node = queue.popleft()
            if node is None:
                gap = True
            else:
                if gap:
                    return False
                queue.append(node.left)
                queue.append(node.right)
        return True
