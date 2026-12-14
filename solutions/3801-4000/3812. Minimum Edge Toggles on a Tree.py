from typing import List


class Solution:
    def minimumFlips(self, n: int, edges: List[List[int]], start: str, target: str) -> List[int]:
        g = [[] for _ in start]
        for i, (a, b) in enumerate(edges):
            g[a].append((b, i))
            g[b].append((a, i))
        order = [(0, -1, -1)]
        for u, p, e in order:
            order.extend((v, u, i) for v, i in g[u] if v != p)
        bad = [x != y for x, y in zip(start, target)]
        use = [False]*len(edges)
        for u, p, e in reversed(order[1:]):
            if bad[u]:
                use[e] = True
                bad[p] = not bad[p]
        return [-1] if bad[0] else [i for i, x in enumerate(use) if x]
