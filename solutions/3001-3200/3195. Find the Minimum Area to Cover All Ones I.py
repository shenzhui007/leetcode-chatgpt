from typing import List


class Solution:
    def minimumArea(self, grid: List[List[int]]) -> int:
        top, left = len(grid), len(grid[0])
        bottom = right = 0
        for i, row in enumerate(grid):
            for j, x in enumerate(row):
                if x:
                    top, left = min(top, i), min(left, j)
                    bottom, right = max(bottom, i), max(right, j)
        return (bottom - top + 1) * (right - left + 1)
