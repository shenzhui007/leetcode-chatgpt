from typing import List


class Solution:
    def maxConsistentColumns(self, grid: List[List[int]], limit: int) -> int:
        cols = list(zip(*grid))
        dp = [1]*len(cols)
        for j, col in enumerate(cols):
            for i in reversed(range(j)):
                if dp[i] >= dp[j] and all(abs(x-y) <= limit for x, y in zip(cols[i], col)):
                    dp[j] = dp[i]+1
        return max(dp)
