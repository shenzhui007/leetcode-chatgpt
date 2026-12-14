from heapq import heappop, heappush
from typing import List


class Solution:
    def findAnswer(self, n: int, edges: List[List[int]]) -> List[bool]:
        graph = [[] for _ in range(n)]
        for i, (u, v, w) in enumerate(edges):
            graph[u].append((v, w, i))
            graph[v].append((u, w, i))

        dist = [float("inf")] * n
        dist[0] = 0
        heap = [(0, 0)]
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            for v, w, _ in graph[u]:
                if d + w < dist[v]:
                    dist[v] = d + w
                    heappush(heap, (dist[v], v))

        answer = [False] * len(edges)
        if dist[-1] == float("inf"):
            return answer

        # Follow every shortest-path predecessor from the destination.
        stack = [n - 1]
        seen = {n - 1}
        while stack:
            v = stack.pop()
            for u, w, i in graph[v]:
                if dist[u] + w == dist[v]:
                    answer[i] = True
                    if u not in seen:
                        seen.add(u)
                        stack.append(u)
        return answer
