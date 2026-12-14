from typing import List


class Solution:
    def minTimeMaxPower(self, n: int, edges: List[List[int]], power: int, cost: List[int], source: int, target: int) -> List[int]:
        from heapq import heappop, heappush
        adj = [[] for _ in range(n)]
        for u, v, w in edges:
            adj[u].append((v, w))
        q = [(0, -power, source)]
        best = [-1]*n
        while q:
            t, neg, i = heappop(q)
            if i == target:
                return [t, -neg]
            if -neg <= best[i]:
                continue
            best[i] = -neg
            rem = -neg-cost[i]
            if rem >= 0:
                for j, w in adj[i]:
                    if rem > best[j]:
                        heappush(q, (t+w, -rem, j))
        return [-1, -1]
