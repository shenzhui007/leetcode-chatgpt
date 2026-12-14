from typing import List

class Solution:
    def maxTaxiEarnings(self, n: int, rides: List[List[int]]) -> int:
        ending = [[] for _ in range(n+1)]
        for start,end,tip in rides:
            ending[end].append((start,end-start+tip))
        dp = [0]*(n+1)
        for i in range(1,n+1):
            dp[i] = dp[i-1]
            for start,earn in ending[i]:
                dp[i] = max(dp[i],dp[start]+earn)
        return dp[n]
