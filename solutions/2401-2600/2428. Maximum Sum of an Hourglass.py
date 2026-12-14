from typing import List

class Solution:
    def maxSum(self, grid: List[List[int]]) -> int:
        best = 0
        for row in range(len(grid) - 2):
            for col in range(len(grid[0]) - 2):
                top = sum(grid[row][col:col + 3])
                bottom = sum(grid[row + 2][col:col + 3])
                best = max(best, top + grid[row + 1][col + 1] + bottom)
        return best
