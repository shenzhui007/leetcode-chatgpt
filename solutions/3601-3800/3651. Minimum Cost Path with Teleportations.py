from typing import List


class Solution:
    def minCost(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        cells = sorted((grid[i][j], i, j) for i in range(m) for j in range(n))
        d = [[float("inf")]*n for _ in grid]
        d[0][0] = 0
        for t in range(k+1):
            if t:
                best = {}
                low = float("inf")
                for x, i, j in reversed(cells):
                    low = min(low, d[i][j])
                    best[x] = low
                for x, i, j in cells:
                    d[i][j] = best[x]
            for i in range(m):
                for j in range(n):
                    x = grid[i][j]
                    if i:
                        d[i][j] = min(d[i][j], d[i-1][j]+x)
                    if j:
                        d[i][j] = min(d[i][j], d[i][j-1]+x)
        return d[-1][-1]
