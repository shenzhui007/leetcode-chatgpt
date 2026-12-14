from typing import List


class Solution:
    def maxScore(self, n: int, k: int, stayScore: List[List[int]], travelScore: List[List[int]]) -> int:
        dp = [0] * n
        for day in reversed(stayScore):
            dp = [max(dp[i] + day[i], max(score + value for score, value in zip(row, dp)))
                  for i, row in enumerate(travelScore)]
        return max(dp)
