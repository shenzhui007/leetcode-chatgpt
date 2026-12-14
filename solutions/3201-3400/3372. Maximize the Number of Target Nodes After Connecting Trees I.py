from typing import List


class Solution:
    def maxTargetNodes(self, edges1: List[List[int]], edges2: List[List[int]], k: int) -> List[int]:
        def counts(edges, radius):
            g = [[] for _ in range(len(edges)+1)]
            for a, b in edges:
                g[a].append(b)
                g[b].append(a)
            for root in range(len(g)):
                stack = [(root, -1, radius)]
                size = 0
                while stack:
                    u, p, d = stack.pop()
                    size += d >= 0
                    if d > 0:
                        stack.extend((v, u, d-1) for v in g[u] if v != p)
                yield size

        bonus = max(counts(edges2, k-1))
        return [x + bonus for x in counts(edges1, k)]
