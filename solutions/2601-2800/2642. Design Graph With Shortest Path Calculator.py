from heapq import heappop, heappush
from math import inf
from typing import List


class Graph:
    def __init__(self, n: int, edges: List[List[int]]):
        self.adj = [[] for _ in range(n)]
        for edge in edges:
            self.addEdge(edge)

    def addEdge(self, edge: List[int]) -> None:
        u, v, cost = edge
        self.adj[u].append((v, cost))

    def shortestPath(self, node1: int, node2: int) -> int:
        dist = [inf] * len(self.adj)
        dist[node1] = 0
        heap = [(0, node1)]
        while heap:
            cost, u = heappop(heap)
            if cost != dist[u]:
                continue
            if u == node2:
                return cost
            for v, weight in self.adj[u]:
                candidate = cost + weight
                if candidate < dist[v]:
                    dist[v] = candidate
                    heappush(heap, (candidate, v))
        return -1
