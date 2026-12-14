from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        cheap = min(p for _, p in items)
        dp = [i//cheap for i in range(budget+1)]
        for x, p in items:
            gain = sum(y%x == 0 for y, _ in items)
            for i in range(budget, p-1, -1):
                dp[i] = max(dp[i], dp[i-p]+gain)
        return dp[-1]
