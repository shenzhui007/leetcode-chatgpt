from typing import List


class Solution:
    def profitableSchemes(self, n: int, minProfit: int, group: List[int], profit: List[int]) -> int:
        mod = 10**9 + 7
        dp = [[0] * (minProfit + 1) for _ in range(n + 1)]
        dp[0][0] = 1
        for people, gain in zip(group, profit):
            for used in range(n - people, -1, -1):
                for earned, ways in enumerate(dp[used]):
                    if ways:
                        total = min(minProfit, earned + gain)
                        dp[used + people][total] = (dp[used + people][total] + ways) % mod
        return sum(row[minProfit] for row in dp) % mod
