from typing import List


class Solution:
    def findMaxPathScore(self, edges: List[List[int]], online: List[bool], k: int) -> int:
        n = len(online)
        g = [[] for _ in online]
        deg = [0]*n
        for u, v, w in edges:
            if online[u] and online[v]:
                g[u].append((v, w))
                deg[v] += 1
        order = [i for i in range(n) if not deg[i]]
        for u in order:
            for v, w in g[u]:
                deg[v] -= 1
                if not deg[v]:
                    order.append(v)
        lo, hi = -1, max((e[2] for e in edges), default=0)+1
        while hi-lo > 1:
            mid = (lo+hi)//2
            d = [k+1]*n
            d[0] = 0
            for u in order:
                if d[u] <= k:
                    for v, w in g[u]:
                        if w >= mid and d[u]+w < d[v]:
                            d[v] = d[u]+w
            if d[-1] <= k:
                lo = mid
            else:
                hi = mid
        return lo
