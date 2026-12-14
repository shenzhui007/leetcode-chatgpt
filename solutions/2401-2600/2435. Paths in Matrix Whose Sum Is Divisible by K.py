from typing import List

class Solution:
    def numberOfPaths(self, grid: List[List[int]], k: int) -> int:
        mod = 10**9 + 7
        row_counts = [[0] * k for _ in range(len(grid[0]) + 1)]
        row_counts[1][0] = 1
        for row in grid:
            for col, value in enumerate(row, 1):
                left, above = row_counts[col - 1], row_counts[col]
                row_counts[col] = [
                    (left[(remainder - value) % k] + above[(remainder - value) % k]) % mod
                    for remainder in range(k)
                ]
        return row_counts[-1][0]
