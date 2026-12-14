from typing import List


class Solution:
    def maxScore(self, grid: List[List[int]]) -> int:
        best = -10**9
        for lines, m, n in ((grid, len(grid), len(grid[0])), (zip(*grid), len(grid[0]), len(grid))):
            for i, line in enumerate(lines):
                total = -10**9
                for j, x in enumerate(line):
                    pair = total+x
                    total = max(x, pair)
                    border = i in (0, m-1) or j in (0, n-1)
                    best = max(best, pair if border else total)
        return best
