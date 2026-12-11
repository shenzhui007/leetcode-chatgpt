from collections import deque
from typing import List


class Solution:
    def distanceK(self, root: "TreeNode", target: "TreeNode", k: int) -> List[int]:
        parent = {root: None}
        stack = [root]
        while stack:
            node = stack.pop()
            for child in (node.left, node.right):
                if child:
                    parent[child] = node
                    stack.append(child)

        queue = deque([target])
        seen = {target}
        for _ in range(k):
            if not queue:
                break
            for _ in range(len(queue)):
                node = queue.popleft()
                for neighbor in (node.left, node.right, parent[node]):
                    if neighbor is not None and neighbor not in seen:
                        seen.add(neighbor)
                        queue.append(neighbor)
        return [node.val for node in queue]
