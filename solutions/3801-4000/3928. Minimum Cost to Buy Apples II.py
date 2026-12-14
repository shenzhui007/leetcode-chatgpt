from typing import List


class Solution:
    def minCost(self, n: int, prices: List[int], roads: List[List[int]]) -> List[int]:
        from heapq import heappop, heappush
        adj = [[] for _ in range(n)]
        for u, v, c, t in roads:
            adj[u].append((v, c, c*t))
            adj[v].append((u, c, c*t))
        ans = prices[:]
        cap = max(prices)

        def distances(s, mode):
            d = [cap]*n
            d[s] = 0
            q = [(0, s)]
            while q:
                x, u = heappop(q)
                if x != d[u]:
                    continue
                for edge in adj[u]:
                    v = edge[0]
                    y = x+edge[mode]
                    if y < d[v]:
                        d[v] = y
                        heappush(q, (y, v))
            return d

        for s in sorted(range(n), key=prices.__getitem__):
            if ans[s] < prices[s]:
                continue
            a, b = distances(s, 1), distances(s, 2)
            for i in range(n):
                ans[i] = min(ans[i], prices[s]+a[i]+b[i])
        return ans
