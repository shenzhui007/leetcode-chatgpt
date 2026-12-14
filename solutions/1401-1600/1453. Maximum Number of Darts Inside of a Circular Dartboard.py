from math import sqrt
from typing import List

class Solution:
    def numPoints(self, darts: List[List[int]], r: int) -> int:
        radius_sq = r * r
        best = 1
        for i, (x1, y1) in enumerate(darts):
            for j in range(i + 1, len(darts)):
                x2, y2 = darts[j]
                dx, dy = x2 - x1, y2 - y1
                distance_sq = dx * dx + dy * dy
                if distance_sq > 4 * radius_sq:
                    continue
                scale = sqrt(radius_sq / distance_sq - 0.25)
                mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
                for side in (-1, 1):
                    cx = mid_x - side * dy * scale
                    cy = mid_y + side * dx * scale
                    covered = sum((x - cx)**2 + (y - cy)**2 <= radius_sq + 1e-7
                                  for x, y in darts)
                    best = max(best, covered)
        return best
