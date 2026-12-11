from typing import List

class Solution:
    def findBall(self, grid: List[List[int]]) -> List[int]:
        cols = len(grid[0])
        def fall(col):
            for row in grid:
                neighbor = col + row[col]
                if not 0 <= neighbor < cols or row[neighbor] != row[col]:
                    return -1
                col = neighbor
            return col
        return [fall(start) for start in range(cols)]
