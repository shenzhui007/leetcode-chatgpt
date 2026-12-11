from typing import List

class Solution:
    def checkXMatrix(self, grid: List[List[int]]) -> bool:
        size = len(grid)
        for row, values in enumerate(grid):
            for col, value in enumerate(values):
                diagonal = row == col or row + col == size - 1
                if bool(value) != diagonal:
                    return False
        return True
