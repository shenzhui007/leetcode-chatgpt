from typing import List


class Solution:
    def minMaxWeight(self, n: int, edges: List[List[int]], threshold: int) -> int:
        from heapq import heappop, heappush
        rev = [[] for _ in range(n)]
        for a, b, w in edges:
            rev[b].append((w, a))
        heap = [(0, 0)]
        seen = set()
        ans = 0
        while heap:
            w, u = heappop(heap)
            if u in seen:
                continue
            seen.add(u)
            ans = max(ans, w)
            for edge in rev[u]:
                heappush(heap, edge)
        return ans if len(seen) == n else -1
