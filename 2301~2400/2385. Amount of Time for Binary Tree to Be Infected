from collections import defaultdict, deque
from typing import Optional

class Solution:
    def amountOfTime(self, root: Optional['TreeNode'], start: int) -> int:
        graph = defaultdict(list)
        stack = [root]
        while stack:
            node = stack.pop()
            for child in (node.left, node.right):
                if child:
                    graph[node.val].append(child.val)
                    graph[child.val].append(node.val)
                    stack.append(child)

        queue = deque([(start, 0)])
        seen = {start}
        while queue:
            node, minutes = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    queue.append((neighbor, minutes + 1))
        return minutes
