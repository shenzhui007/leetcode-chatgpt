from typing import List


class Solution:
    def maxSubgraphScore(self, n: int, edges: List[List[int]], good: List[int]) -> List[int]:
        g = [[] for _ in good]
        for a, b in edges:
            g[a].append(b)
            g[b].append(a)
        order = [(0, -1)]
        for u, p in order:
            order.extend((v, u) for v in g[u] if v != p)
        score = [2*x-1 for x in good]
        for u, p in reversed(order[1:]):
            score[p] += max(0, score[u])
        for u, p in order[1:]:
            score[u] += max(0, score[p]-max(0, score[u]))
        return score
