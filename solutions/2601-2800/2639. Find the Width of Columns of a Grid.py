from typing import List


class Solution:
    def findColumnWidth(self, grid: List[List[int]]) -> List[int]:
        widths = [0] * len(grid[0])
        for row in grid:
            for j, value in enumerate(row):
                widths[j] = max(widths[j], len(str(value)))
        return widths
