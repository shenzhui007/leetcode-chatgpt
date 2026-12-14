from heapq import heappush, heappushpop
from typing import Optional


class Solution:
    def kthLargestLevelSum(self, root: Optional[TreeNode], k: int) -> int:
        top = []
        level = [root]
        while level:
            total = sum(node.val for node in level)
            if len(top) < k:
                heappush(top, total)
            else:
                heappushpop(top, total)
            level = [child for node in level for child in (node.left, node.right) if child]
        return top[0] if len(top) == k else -1
