from typing import List

class Solution:
    def maximumDetonation(self, bombs: List[List[int]]) -> int:
        size = len(bombs)
        graph = [[] for _ in range(size)]
        for i, (x, y, radius) in enumerate(bombs):
            limit = radius * radius
            for j, (other_x, other_y, _) in enumerate(bombs):
                if i != j and (x - other_x)**2 + (y - other_y)**2 <= limit:
                    graph[i].append(j)

        best = 0
        for start in range(size):
            visited = {start}
            stack = [start]
            while stack:
                node = stack.pop()
                for neighbor in graph[node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        stack.append(neighbor)
            best = max(best, len(visited))
            if best == size:
                break
        return best
