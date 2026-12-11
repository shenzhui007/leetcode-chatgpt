from bisect import bisect_left
from typing import List


class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        dp = [0] * (len(days) + 1)
        for i in range(len(days) - 1, -1, -1):
            dp[i] = min(cost + dp[bisect_left(days, days[i] + duration)]
                        for duration, cost in zip((1, 7, 30), costs))
        return dp[0]
