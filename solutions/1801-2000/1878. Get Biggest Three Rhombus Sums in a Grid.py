from typing import List

class Solution:
    def getBiggestThree(self, grid: List[List[int]]) -> List[int]:
        rows, cols = len(grid), len(grid[0])
        best = set()

        def keep(value):
            best.add(value)
            if len(best) > 3:
                best.remove(min(best))

        for r in range(rows):
            for c in range(cols):
                keep(grid[r][c])
                radius = min(r, c, rows - r - 1, cols - c - 1)
                for k in range(1, radius + 1):
                    total = 0
                    for i in range(k):
                        total += grid[r - k + i][c + i]
                        total += grid[r + i][c + k - i]
                        total += grid[r + k - i][c - i]
                        total += grid[r - i][c - k + i]
                    keep(total)
        return sorted(best, reverse=True)
