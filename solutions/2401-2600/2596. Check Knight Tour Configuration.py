from typing import List


class Solution:
    def checkValidGrid(self, grid: List[List[int]]) -> bool:
        if grid[0][0] != 0:
            return False
        n = len(grid)
        path = [None] * (n * n)
        for r, row in enumerate(grid):
            for c, step in enumerate(row):
                path[step] = (r, c)
        for i in range(1, len(path)):
            r, c = path[i - 1]
            x, y = path[i]
            if (r - x) ** 2 + (c - y) ** 2 != 5:
                return False
        return True
