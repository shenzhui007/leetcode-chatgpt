from typing import List

class Solution:
    def minTrioDegree(self, n: int, edges: List[List[int]]) -> int:
        degree = [0] * (n + 1)
        forward = [set() for _ in range(n + 1)]
        for u, v in edges:
            degree[u] += 1
            degree[v] += 1
            if u > v:
                u, v = v, u
            forward[u].add(v)
        best = float('inf')
        for u in range(1, n + 1):
            for v in forward[u]:
                for w in forward[u] & forward[v]:
                    best = min(best, degree[u] + degree[v] + degree[w] - 6)
        return -1 if best == float('inf') else best
