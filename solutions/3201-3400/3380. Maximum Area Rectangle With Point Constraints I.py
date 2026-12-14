from typing import List


class Solution:
    def maxRectangleArea(self, points: List[List[int]]) -> int:
        seen = set(map(tuple, points))
        best = -1
        for a, b in points:
            for c, d in points:
                if a < c and b < d and (a, d) in seen and (c, b) in seen:
                    if sum(a <= x <= c and b <= y <= d for x, y in points) == 4:
                        best = max(best, (c-a)*(d-b))
        return best
