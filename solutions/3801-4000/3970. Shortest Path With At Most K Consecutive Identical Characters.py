from typing import List


class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], labels: str, k: int) -> int:
        from heapq import heappop, heappush
        adj = [[] for _ in labels]
        for u, v, w in edges:
            adj[u].append((v, w))
        q = [(0, 0, 1)]
        limit = [k+1]*n
        while q:
            d, i, run = heappop(q)
            if run >= limit[i]:
                continue
            if i == n-1:
                return d
            limit[i] = run
            for j, w in adj[i]:
                r = run+1 if labels[i] == labels[j] else 1
                if r < limit[j]:
                    heappush(q, (d+w, j, r))
        return -1
