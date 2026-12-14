from typing import List

class Solution:
    def onesMinusZeros(self, grid: List[List[int]]) -> List[List[int]]:
        rows = [2 * sum(row) - len(row) for row in grid]
        columns = [2 * sum(column) - len(grid) for column in zip(*grid)]
        return [[row + column for column in columns] for row in rows]
