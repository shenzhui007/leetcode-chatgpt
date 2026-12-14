from typing import List


class Solution:
    def minIncrease(self, n: int, edges: List[List[int]], cost: List[int]) -> int:
        g = [[] for _ in cost]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        order = [(0, -1)]
        for u, p in order:
            order.extend((v, u) for v in g[u] if v != p)
        score = cost.copy()
        ans = 0
        for u, p in reversed(order):
            top = max((score[v] for v in g[u] if v != p), default=0)
            score[u] += top
            ans += sum(score[v] < top for v in g[u] if v != p)
        return ans
