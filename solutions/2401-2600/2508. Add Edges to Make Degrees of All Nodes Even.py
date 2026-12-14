from typing import List

class Solution:
    def isPossible(self, n: int, edges: List[List[int]]) -> bool:
        graph = [set() for _ in range(n + 1)]
        for a, b in edges:
            graph[a].add(b)
            graph[b].add(a)

        odd = [node for node in range(1, n + 1) if len(graph[node]) % 2]
        if not odd:
            return True
        if len(odd) == 2:
            a, b = odd
            return b not in graph[a] or any(
                node != a and node != b and node not in graph[a] and node not in graph[b]
                for node in range(1, n + 1)
            )
        if len(odd) == 4:
            a, b, c, d = odd
            return any(
                y not in graph[x] and w not in graph[z]
                for x, y, z, w in ((a, b, c, d), (a, c, b, d), (a, d, b, c))
            )
        return False
