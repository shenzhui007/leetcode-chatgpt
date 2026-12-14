from typing import List

class Solution:
    def maxBuilding(self, n: int, restrictions: List[List[int]]) -> int:
        bounds = sorted([[1, 0]] + [list(item) for item in restrictions])
        if bounds[-1][0] != n:
            bounds.append([n, n - 1])
        for i in range(1, len(bounds)):
            x, height = bounds[i]
            prev_x, prev_height = bounds[i - 1]
            bounds[i][1] = min(height, prev_height + x - prev_x)
        for i in range(len(bounds) - 2, -1, -1):
            x, height = bounds[i]
            next_x, next_height = bounds[i + 1]
            bounds[i][1] = min(height, next_height + next_x - x)
        best = 0
        for (x, a), (y, b) in zip(bounds, bounds[1:]):
            best = max(best, (a + b + y - x) // 2)
        return best
