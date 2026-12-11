from typing import List

class Solution:
    def minCost(self, maxTime: int, edges: List[List[int]], passingFees: List[int]) -> int:
        n = len(passingFees)
        inf = float('inf')
        dp = [[inf] * n for _ in range(maxTime + 1)]
        dp[0][0] = passingFees[0]
        for time in range(1,maxTime+1):
            for a,b,duration in edges:
                if time < duration:
                    continue
                previous = dp[time-duration]
                dp[time][a] = min(dp[time][a], previous[b] + passingFees[a])
                dp[time][b] = min(dp[time][b], previous[a] + passingFees[b])
        best = min(row[-1] for row in dp)
        return -1 if best == inf else best
