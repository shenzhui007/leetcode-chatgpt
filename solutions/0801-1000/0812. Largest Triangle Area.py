from itertools import combinations
from typing import List


class Solution:
    def largestTriangleArea(self, points: List[List[int]]) -> float:
        best = 0
        for (ax, ay), (bx, by), (cx, cy) in combinations(points, 3):
            doubled = abs((bx - ax) * (cy - ay) - (by - ay) * (cx - ax))
            best = max(best, doubled)
        return best / 2
