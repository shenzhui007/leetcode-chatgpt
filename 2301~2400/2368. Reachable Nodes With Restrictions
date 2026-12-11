from typing import List

class Solution:
    def reachableNodes(self, n: int, edges: List[List[int]], restricted: List[int]) -> int:
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        blocked = set(restricted)
        blocked.add(0)
        stack = [0]
        count = 0
        while stack:
            node = stack.pop()
            count += 1
            for neighbor in graph[node]:
                if neighbor not in blocked:
                    blocked.add(neighbor)
                    stack.append(neighbor)
        return count
