from collections import deque
from typing import List

class Solution:
    def largestPathValue(self, colors: str, edges: List[List[int]]) -> int:
        n = len(colors)
        graph = [[] for _ in colors]
        indegree = [0] * n
        for u, v in edges:
            graph[u].append(v)
            indegree[v] += 1
        counts = [[0] * 26 for _ in colors]
        queue = deque(i for i, degree in enumerate(indegree) if degree == 0)
        visited = best = 0
        while queue:
            u = queue.popleft()
            visited += 1
            counts[u][ord(colors[u]) - 97] += 1
            best = max(best, max(counts[u]))
            for v in graph[u]:
                for c in range(26):
                    if counts[u][c] > counts[v][c]:
                        counts[v][c] = counts[u][c]
                indegree[v] -= 1
                if indegree[v] == 0:
                    queue.append(v)
        return best if visited == n else -1
