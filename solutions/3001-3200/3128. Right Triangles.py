from typing import List


class Solution:
    def numberOfRightTriangles(self, grid: List[List[int]]) -> int:
        columns = [0] * len(grid[0])
        for row in grid:
            for j, x in enumerate(row):
                columns[j] += x

        total = 0
        for row in grid:
            others = sum(row) - 1
            for j, x in enumerate(row):
                if x:
                    total += others * (columns[j] - 1)
        return total
