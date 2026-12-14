from typing import List


class Solution:
    def maximumScoreAfterOperations(self, edges: List[List[int]], values: List[int]) -> int:
        n = len(values)
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        parent = [-1] * n
        order = [0]
        for u in order:
            for v in adj[u]:
                if v != parent[u]:
                    parent[v] = u
                    order.append(v)

        # Keep this node or protect each of its child subtrees independently.
        keep = values.copy()
        for u in reversed(order):
            children = sum(keep[v] for v in adj[u] if v != parent[u])
            if children:
                keep[u] = min(values[u], children)
        return sum(values) - keep[0]
