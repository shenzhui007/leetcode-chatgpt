from typing import List

class Solution:
    def maxProductPath(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        products = [[None] * cols for _ in grid]
        for r, row in enumerate(grid):
            for c, value in enumerate(row):
                if r == 0 and c == 0:
                    products[r][c] = (value, value)
                    continue
                options = []
                if r:
                    options.extend(value * product for product in products[r - 1][c])
                if c:
                    options.extend(value * product for product in products[r][c - 1])
                products[r][c] = (min(options), max(options))
        best = products[-1][-1][1]
        return best % (10**9 + 7) if best >= 0 else -1
