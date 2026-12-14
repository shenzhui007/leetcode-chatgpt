from typing import List

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        costs = [float('inf')] * n
        costs[0] = 0
        added = [False] * n
        total = 0
        for _ in range(n):
            node = min((i for i in range(n) if not added[i]), key=costs.__getitem__)
            total += costs[node]
            added[node] = True
            x, y = points[node]
            for i, (other_x, other_y) in enumerate(points):
                if not added[i]:
                    costs[i] = min(costs[i], abs(x - other_x) + abs(y - other_y))
        return total
