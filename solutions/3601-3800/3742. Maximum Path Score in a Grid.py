from typing import List


class Solution:
    def maxPathScore(self, grid: List[List[int]], k: int) -> int:
        n = len(grid[0])
        k = min(k, len(grid)+n-2)
        bad = [-10000]*(k+1)
        dp = [bad]*n
        dp[0] = [0]*(k+1)
        for row in grid:
            left = bad
            for j, x in enumerate(row):
                a = list(map(max, dp[j], left))
                if x:
                    a = [-10000]+[v+x for v in a[:-1]]
                dp[j] = left = a
        return max(-1, dp[-1][-1])
