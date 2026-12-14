from typing import List


class Solution:
    def sortMatrix(self, grid: List[List[int]]) -> List[List[int]]:
        n = len(grid)
        for d in range(1-n, n):
            rows = range(max(0, d), min(n, n+d))
            values = sorted((grid[i][i-d] for i in rows), reverse=d >= 0)
            for i, x in zip(rows, values):
                grid[i][i-d] = x
        return grid
