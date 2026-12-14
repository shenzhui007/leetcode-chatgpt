from typing import List


class Solution:
    def maximumAmount(self, coins: List[List[int]]) -> int:
        dp = [[float("-inf")]*3 for _ in range(len(coins[0])+1)]
        dp[1] = [0]*3
        for row in coins:
            for j, x in enumerate(row, 1):
                prev = list(map(max, dp[j], dp[j-1]))
                dp[j] = [prev[0]+x] + [max(prev[t]+x, prev[t-1]) for t in (1, 2)]
        return dp[-1][2]
