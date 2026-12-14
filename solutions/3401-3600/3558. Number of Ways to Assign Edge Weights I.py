from typing import List


class Solution:
    def assignEdgeWeights(self, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(len(edges)+2)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        stack = [(1, 0, 0)]
        depth = 0
        while stack:
            u, p, d = stack.pop()
            depth = max(depth, d)
            stack.extend((v, u, d+1) for v in graph[u] if v != p)
        return pow(2, depth-1, 1000000007)
