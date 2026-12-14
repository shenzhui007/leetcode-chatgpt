from typing import List


class Solution:
    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        seen = [False] * n
        complete = 0
        for start in range(n):
            if seen[start]:
                continue
            stack = [start]
            seen[start] = True
            size = degree_sum = 0
            while stack:
                u = stack.pop()
                size += 1
                degree_sum += len(adj[u])
                for v in adj[u]:
                    if not seen[v]:
                        seen[v] = True
                        stack.append(v)
            if degree_sum == size * (size - 1):
                complete += 1
        return complete
