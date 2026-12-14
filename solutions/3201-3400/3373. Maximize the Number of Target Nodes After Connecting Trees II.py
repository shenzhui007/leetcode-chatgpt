from typing import List


class Solution:
    def maxTargetNodes(self, edges1: List[List[int]], edges2: List[List[int]]) -> List[int]:
        def colors(edges):
            g = [[] for _ in range(len(edges)+1)]
            for a, b in edges:
                g[a].append(b)
                g[b].append(a)
            c = [-1] * len(g)
            c[0] = 0
            stack = [0]
            while stack:
                u = stack.pop()
                for v in g[u]:
                    if c[v] < 0:
                        c[v] = 1 - c[u]
                        stack.append(v)
            return c, [c.count(0), c.count(1)]

        c, sizes = colors(edges1)
        bonus = max(colors(edges2)[1])
        return [sizes[x] + bonus for x in c]
