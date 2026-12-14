from typing import List


class Solution:
    def minCost(self, n: int, edges: List[List[int]]) -> int:
        from heapq import heappop, heappush
        g = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w))
            g[v].append((u, 2*w))
        heap = [(0, 0)]
        seen = set()
        while heap:
            cost, u = heappop(heap)
            if u == n-1:
                return cost
            if u in seen:
                continue
            seen.add(u)
            for v, w in g[u]:
                if v not in seen:
                    heappush(heap, (cost+w, v))
        return -1
