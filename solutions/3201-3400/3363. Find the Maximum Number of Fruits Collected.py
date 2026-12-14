from typing import List


class Solution:
    def maxCollectedFruits(self, fruits: List[List[int]]) -> int:
        n = len(fruits)

        def side(grid):
            dp = {n-1: grid[0][-1]}
            for i in range(1, n-1):
                dp = {j: grid[i][j] + max(dp.get(k, 0) for k in (j-1, j, j+1))
                      for j in range(max(i+1, n-1-i), n)}
            return dp[n-1]

        return sum(fruits[i][i] for i in range(n)) + side(fruits) + side(list(zip(*fruits)))
