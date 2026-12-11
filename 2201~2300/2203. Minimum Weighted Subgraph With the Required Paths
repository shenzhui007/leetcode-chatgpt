from heapq import heappop, heappush
from typing import List

class Solution:
    def minimumWeight(self, n: int, edges: List[List[int]], src1: int, src2: int, dest: int) -> int:
        graph = [[] for _ in range(n)]
        reverse = [[] for _ in range(n)]
        for start, end, weight in edges:
            graph[start].append((end, weight))
            reverse[end].append((start, weight))

        def distances(adjacency, start):
            dist = [float('inf')] * n
            dist[start] = 0
            queue = [(0, start)]
            while queue:
                cost, node = heappop(queue)
                if cost != dist[node]:
                    continue
                for neighbor, weight in adjacency[node]:
                    candidate = cost + weight
                    if candidate < dist[neighbor]:
                        dist[neighbor] = candidate
                        heappush(queue, (candidate, neighbor))
            return dist

        first = distances(graph, src1)
        second = distances(graph, src2)
        remaining = distances(reverse, dest)
        best = min(a + b + c for a, b, c in zip(first, second, remaining))
        return -1 if best == float('inf') else best
