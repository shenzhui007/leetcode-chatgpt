from itertools import combinations
from typing import List


class Solution:
    def numberOfSets(self, n: int, maxDistance: int, roads: List[List[int]]) -> int:
        direct = [[maxDistance + 1] * n for _ in range(n)]
        for i in range(n):
            direct[i][i] = 0
        for u, v, w in roads:
            direct[u][v] = direct[v][u] = min(direct[u][v], w)

        total = 0
        for size in range(n + 1):
            for opened in combinations(range(n), size):
                dist = [row.copy() for row in direct]
                # Only open branches may be used as intermediate stops.
                for k in opened:
                    for i in opened:
                        for j in opened:
                            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
                total += all(dist[i][j] <= maxDistance for i, j in combinations(opened, 2))
        return total
