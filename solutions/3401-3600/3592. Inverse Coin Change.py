from typing import List


class Solution:
    def findCoins(self, numWays: List[int]) -> List[int]:
        n = len(numWays)
        dp = [1]+[0]*n
        coins = []
        for x, target in enumerate(numWays, 1):
            if dp[x] == target:
                continue
            if dp[x]+1 != target:
                return []
            coins.append(x)
            for i in range(x, n+1):
                dp[i] += dp[i-x]
        return coins
