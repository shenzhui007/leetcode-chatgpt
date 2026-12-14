from typing import List


class Solution:
    def minEdgeReversals(self, n: int, edges: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append((v, 1))
            graph[v].append((u, -1))

        # Moving the root across an edge changes only that edge's required direction.
        base = 0
        offset = [0] * n
        stack = [(0, -1)]
        while stack:
            u, parent = stack.pop()
            for v, delta in graph[u]:
                if v != parent:
                    if delta == -1:
                        base += 1
                    offset[v] = offset[u] + delta
                    stack.append((v, u))
        return [base + change for change in offset]
