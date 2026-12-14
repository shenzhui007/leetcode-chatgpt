from collections import deque
from typing import List


class Solution:
    def findShortestCycle(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        best = n + 1
        for start in range(n):
            dist = [-1] * n
            dist[start] = 0
            queue = deque([(start, -1)])
            while queue:
                u, parent = queue.popleft()
                for v in graph[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        queue.append((v, u))
                    elif v != parent:
                        best = min(best, dist[u] + dist[v] + 1)
                        if best == 3:
                            return 3
        return best if best <= n else -1
