from typing import List


class Solution:
    def lastVisitedCell(self, grid: List[List[str]]) -> List[int]:
        moves = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
        seen = set()
        i = j = 0
        while True:
            seen.add((i, j))
            a, b = moves[grid[i][j]]
            x, y = i + a, j + b
            if not (0 <= x < len(grid) and 0 <= y < len(grid[0])) or (x, y) in seen:
                return [i, j]
            i, j = x, y
