from itertools import accumulate
from typing import List

class Solution:
    def largestMagicSquare(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        row_sum = [[0] + list(accumulate(row)) for row in grid]
        col_sum = [[0] + list(accumulate(col)) for col in zip(*grid)]
        for size in range(min(rows, cols), 1, -1):
            for r in range(rows - size + 1):
                for c in range(cols - size + 1):
                    target = row_sum[r][c + size] - row_sum[r][c]
                    if any(row_sum[i][c + size] - row_sum[i][c] != target
                           for i in range(r + 1, r + size)):
                        continue
                    if any(col_sum[j][r + size] - col_sum[j][r] != target
                           for j in range(c, c + size)):
                        continue
                    if sum(grid[r + i][c + i] for i in range(size)) != target:
                        continue
                    if sum(grid[r + i][c + size - 1 - i] for i in range(size)) == target:
                        return size
        return 1
