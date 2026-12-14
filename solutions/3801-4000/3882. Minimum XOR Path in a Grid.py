from typing import List


class Solution:
    def minCost(self, grid: List[List[int]]) -> int:
        dp = [set() for _ in grid[0]]
        dp[0].add(0)
        for row in grid:
            left = set()
            for j, x in enumerate(row):
                left = dp[j] = {x ^ y for y in left | dp[j]}
        return min(dp[-1])
