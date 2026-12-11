from typing import List

class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        mod = 10**9 + 7
        rows, cols = len(grid), len(grid[0])
        cells = sorted((value, row, col) for row, values in enumerate(grid)
                       for col, value in enumerate(values))
        paths = [[0] * cols for _ in range(rows)]
        total = 0
        for value, row, col in cells:
            count = 1
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                r, c = row + dr, col + dc
                if 0 <= r < rows and 0 <= c < cols and grid[r][c] < value:
                    count += paths[r][c]
            paths[row][col] = count % mod
            total += paths[row][col]
        return total % mod
