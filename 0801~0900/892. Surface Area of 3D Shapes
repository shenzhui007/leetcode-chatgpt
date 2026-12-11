from typing import List


class Solution:
    def surfaceArea(self, grid: List[List[int]]) -> int:
        area = 0
        for r, row in enumerate(grid):
            for c, height in enumerate(row):
                if height:
                    area += 4 * height + 2
                    if r:
                        area -= 2 * min(height, grid[r - 1][c])
                    if c:
                        area -= 2 * min(height, row[c - 1])
        return area
