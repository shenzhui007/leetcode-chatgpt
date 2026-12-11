from typing import List


class Solution:
    def projectionArea(self, grid: List[List[int]]) -> int:
        top = sum(height > 0 for row in grid for height in row)
        return top + sum(map(max, grid)) + sum(map(max, zip(*grid)))
