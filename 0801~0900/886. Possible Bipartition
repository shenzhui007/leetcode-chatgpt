from collections import deque
from typing import List


class Solution:
    def possibleBipartition(self, n: int, dislikes: List[List[int]]) -> bool:
        graph = [[] for _ in range(n + 1)]
        for a, b in dislikes:
            graph[a].append(b)
            graph[b].append(a)
        colors = [0] * (n + 1)
        for start in range(1, n + 1):
            if colors[start]:
                continue
            colors[start] = 1
            queue = deque([start])
            while queue:
                u = queue.popleft()
                for v in graph[u]:
                    if colors[v] == colors[u]:
                        return False
                    if colors[v] == 0:
                        colors[v] = -colors[u]
                        queue.append(v)
        return True
