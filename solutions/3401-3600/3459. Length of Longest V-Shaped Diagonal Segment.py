from typing import List


class Solution:
    def lenOfVDiagonal(self, grid: List[List[int]]) -> int:
        from functools import cache
        m, n = len(grid), len(grid[0])
        dirs = [(1, 1), (1, -1), (-1, -1), (-1, 1)]

        @cache
        def walk(i, j, d, turn):
            x, y = dirs[d]
            a, b = i+x, j+y
            if not (0 <= a < m and 0 <= b < n and grid[a][b] == (0 if grid[i][j] == 2 else 2)):
                return 0
            best = walk(a, b, d, turn)
            if turn:
                best = max(best, walk(a, b, (d+1)%4, False))
            return 1 + best

        return max((1 + walk(i, j, d, True) for i in range(m) for j in range(n)
                    if grid[i][j] == 1 for d in range(4)), default=0)
