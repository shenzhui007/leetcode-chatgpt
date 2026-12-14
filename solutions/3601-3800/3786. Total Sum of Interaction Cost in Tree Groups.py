from typing import List


class Solution:
    def interactionCosts(self, n: int, edges: List[List[int]], group: List[int]) -> int:
        from collections import Counter
        g = [[] for _ in group]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        order = [(0, -1)]
        for u, p in order:
            order.extend((v, u) for v in g[u] if v != p)
        ans = 0
        for x, total in Counter(group).items():
            cnt = [int(v == x) for v in group]
            for u, p in reversed(order[1:]):
                ans += cnt[u]*(total-cnt[u])
                cnt[p] += cnt[u]
        return ans
