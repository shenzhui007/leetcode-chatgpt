from typing import List

class Solution:
    def minReorder(self, n: int, connections: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]
        for start, end in connections:
            graph[start].append((end, 1))
            graph[end].append((start, 0))
        changes = 0
        stack = [(0, -1)]
        while stack:
            city, parent = stack.pop()
            for neighbor, outward in graph[city]:
                if neighbor != parent:
                    changes += outward
                    stack.append((neighbor, city))
        return changes
