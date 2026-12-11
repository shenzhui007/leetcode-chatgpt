from math import inf
from typing import List

class Solution:
    def minScore(self, n: int, roads: List[List[int]]) -> int:
        graph = [[] for _ in range(n + 1)]
        for a, b, distance in roads:
            graph[a].append((b, distance))
            graph[b].append((a, distance))
        seen = {1}
        order = [1]
        answer = inf
        for city in order:
            for neighbor, distance in graph[city]:
                answer = min(answer, distance)
                if neighbor not in seen:
                    seen.add(neighbor)
                    order.append(neighbor)
        return answer
