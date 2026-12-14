from typing import List


class Solution:
    def maxScore(self, grid: List[List[int]]) -> int:
        low = [float("inf")] * len(grid[0])
        best = float("-inf")
        for row in grid:
            left = float("inf")
            for j, x in enumerate(row):
                start = min(left, low[j])
                best = max(best, x - start)
                left = low[j] = min(start, x)
        return best
