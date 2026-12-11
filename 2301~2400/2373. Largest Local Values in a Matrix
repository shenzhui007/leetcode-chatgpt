from typing import List

class Solution:
    def largestLocal(self, grid: List[List[int]]) -> List[List[int]]:
        width = len(grid) - 2
        return [[max(grid[row + dr][col + dc] for dr in range(3) for dc in range(3))
                 for col in range(width)] for row in range(width)]
