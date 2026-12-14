from typing import List


class Solution:
    def specialGrid(self, N: int) -> List[List[int]]:
        grid = [[0]]
        for i in range(N):
            size = 4**i
            grid = [[x+3*size for x in row] + row for row in grid] + [
                [x+2*size for x in row] + [x+size for x in row] for row in grid]
        return grid
