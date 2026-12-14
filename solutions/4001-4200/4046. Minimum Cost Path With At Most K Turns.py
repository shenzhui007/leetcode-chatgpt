from typing import List


class Solution:
    def minCost(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        inf = 10**12
        dp = [[inf] * n for _ in grid]
        dp[0][0] = grid[0][0]
        for _ in range(k + 1):
            nxt = [row.copy() for row in dp]
            for i in range(m):
                for order in (range(n), reversed(range(n))):
                    cost = inf
                    for j in order:
                        cost = min(dp[i][j], cost + grid[i][j])
                        nxt[i][j] = min(nxt[i][j], cost)
            for j in range(n):
                for order in (range(m), reversed(range(m))):
                    cost = inf
                    for i in order:
                        cost = min(dp[i][j], cost + grid[i][j])
                        nxt[i][j] = min(nxt[i][j], cost)
            if dp == nxt:
                break
            dp = nxt
        return dp[-1][-1] if dp[-1][-1] < inf else -1
