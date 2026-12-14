from typing import List


class Solution:
    def minTime(self, n: int, edges: List[List[int]]) -> int:
        from heapq import heappop, heappush
        g = [[] for _ in range(n)]
        for u, v, a, b in edges:
            g[u].append((v, a, b))
        heap = [(0, 0)]
        seen = set()
        while heap:
            t, u = heappop(heap)
            if u == n-1:
                return t
            if u in seen:
                continue
            seen.add(u)
            for v, a, b in g[u]:
                if v not in seen and max(a, t) <= b:
                    heappush(heap, (max(a, t)+1, v))
        return -1
