from typing import List


class Solution:
    def countPathsWithXorValue(self, grid: List[List[int]], k: int) -> int:
        dp = [[0]*16 for _ in range(len(grid[0])+1)]
        dp[1][0] = 1
        for row in grid:
            for j, x in enumerate(row, 1):
                dp[j] = [(dp[j][v^x] + dp[j-1][v^x]) % 1000000007 for v in range(16)]
        return dp[-1][k]
