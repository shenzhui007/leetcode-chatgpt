from collections import deque
from typing import Optional


class Solution:
    def maxLevelSum(self, root: Optional["TreeNode"]) -> int:
        queue=deque([root])
        depth=0
        best=float("-inf")
        answer=1
        while queue:
            depth+=1
            total=0
            for _ in range(len(queue)):
                node=queue.popleft()
                total+=node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            if total>best:
                best=total
                answer=depth
        return answer
