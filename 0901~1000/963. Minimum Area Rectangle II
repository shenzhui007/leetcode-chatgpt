from collections import defaultdict
from itertools import combinations
from typing import List


class Solution:
    def minAreaFreeRect(self, points: List[List[int]]) -> float:
        diagonals = defaultdict(list)
        best = float("inf")
        for a, b in combinations(points, 2):
            dx, dy = a[0] - b[0], a[1] - b[1]
            key = (a[0] + b[0], a[1] + b[1], dx*dx + dy*dy)
            for c, d in diagonals[key]:
                ux, uy = c[0] - a[0], c[1] - a[1]
                vx, vy = d[0] - a[0], d[1] - a[1]
                area = abs(ux * vy - uy * vx)
                if area:
                    best = min(best, area)
            diagonals[key].append((a, b))
        return float(best) if best != float("inf") else 0.0
