from typing import List


class Solution:
    def maxMoves(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        rows = set(range(m))
        for col in range(n - 1):
            reachable = set()
            for row in rows:
                for r in (row - 1, row, row + 1):
                    if 0 <= r < m and grid[r][col + 1] > grid[row][col]:
                        reachable.add(r)
            if not reachable:
                return col
            rows = reachable
        return n - 1
