from typing import List


class Solution:
    def minCost(self, n: int, colors: str, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        order = [(0, -1)]
        for u, p in order:
            order.extend((v, u) for v in adj[u] if v != p)
        size = [1] * n
        gain = [0] * n
        base = best = 0
        for u, p in reversed(order):
            if colors[u] == "R":
                base += size[u]
                gain[u] += size[u]
            else:
                gain[u] -= size[u]
            best = max(best, gain[u])
            if p >= 0:
                size[p] += size[u]
                gain[p] += max(0, gain[u])
        return base - best
