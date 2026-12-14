from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        if n <= 1:
            return 0
        
        # dp[i][0] represents the maximum profit on day i if you don't own any stock
        # dp[i][1] represents the maximum profit on day i if you own a stock
        # dp[i][2] represents the maximum profit on day i if you sold a stock on day i-1
        dp = [[0] * 3 for _ in range(n)]
        
        dp[0][1] = -prices[0]
        
        for i in range(1, n):
            dp[i][0] = max(dp[i-1][0], dp[i-1][2])
            dp[i][1] = max(dp[i-1][1], dp[i-1][0] - prices[i])
            dp[i][2] = dp[i-1][1] + prices[i]
        
        return max(dp[n-1][0], dp[n-1][2])
