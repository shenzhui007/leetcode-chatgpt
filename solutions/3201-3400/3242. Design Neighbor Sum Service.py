from typing import List


class NeighborSum:
    def __init__(self, grid: List[List[int]]):
        self.grid = grid
        self.pos = {x: (i, j) for i, row in enumerate(grid) for j, x in enumerate(row)}

    def nearby(self, value, distance):
        i, j = self.pos[value]
        n = len(self.grid)
        return sum(self.grid[a][b] for a in range(max(i-1, 0), min(i+2, n))
                   for b in range(max(j-1, 0), min(j+2, n)) if abs(a-i) + abs(b-j) == distance)

    def adjacentSum(self, value: int) -> int:
        return self.nearby(value, 1)

    def diagonalSum(self, value: int) -> int:
        return self.nearby(value, 2)
