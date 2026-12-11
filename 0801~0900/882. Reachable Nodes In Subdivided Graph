import heapq
from typing import List


class Solution:
    def reachableNodes(self, edges: List[List[int]], maxMoves: int, n: int) -> int:
        graph = [[] for _ in range(n)]
        for u, v, count in edges:
            graph[u].append((v, count + 1))
            graph[v].append((u, count + 1))
        dist = [float("inf")] * n
        dist[0] = 0
        queue = [(0, 0)]
        while queue:
            d, u = heapq.heappop(queue)
            if d != dist[u]:
                continue
            for v, cost in graph[u]:
                nd = d + cost
                if nd <= maxMoves and nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(queue, (nd, v))

        answer = sum(d <= maxMoves for d in dist)
        for u, v, count in edges:
            answer += min(count, max(0, maxMoves - dist[u]) + max(0, maxMoves - dist[v]))
        return answer
