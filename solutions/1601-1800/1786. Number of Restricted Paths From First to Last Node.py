from heapq import heappop, heappush
from typing import List

class Solution:
    def countRestrictedPaths(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n + 1)]
        for u, v, weight in edges:
            graph[u].append((v, weight))
            graph[v].append((u, weight))
        distance = [float('inf')] * (n + 1)
        distance[n] = 0
        heap = [(0, n)]
        paths = [0] * (n + 1)
        paths[n] = 1
        mod = 10**9 + 7
        while heap:
            dist, u = heappop(heap)
            if dist != distance[u]:
                continue
            if u == 1:
                return paths[u]
            for v, weight in graph[u]:
                if dist + weight < distance[v]:
                    distance[v] = dist + weight
                    heappush(heap, (distance[v], v))
                if distance[v] > dist:
                    paths[v] = (paths[v] + paths[u]) % mod
        return 0
