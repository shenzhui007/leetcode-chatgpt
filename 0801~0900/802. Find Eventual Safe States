from collections import deque
from typing import List


class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        reverse = [[] for _ in graph]
        remaining = [len(neighbors) for neighbors in graph]
        for u, neighbors in enumerate(graph):
            for v in neighbors:
                reverse[v].append(u)

        queue = deque(i for i, degree in enumerate(remaining) if degree == 0)
        # A node becomes safe when every outgoing edge leads to a safe node.
        while queue:
            v = queue.popleft()
            for u in reverse[v]:
                remaining[u] -= 1
                if remaining[u] == 0:
                    queue.append(u)
        return [i for i, degree in enumerate(remaining) if degree == 0]
