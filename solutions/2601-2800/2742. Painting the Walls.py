from typing import List


class Solution:
    def paintWalls(self, cost: List[int], time: List[int]) -> int:
        n = len(cost)
        # dp[k] is the minimum cost to cover at least k walls.
        dp = [0] + [sum(cost) + 1] * n
        for price, hours in zip(cost, time):
            for k in range(n, 0, -1):
                dp[k] = min(dp[k], price + dp[max(0, k - hours - 1)])
        return dp[n]
