from typing import List


class Solution:
    def minScoreTriangulation(self, values: List[int]) -> int:
        n = len(values)
        dp = [[0]*n for _ in range(n)]
        for width in range(2, n):
            for i in range(n-width):
                j = i+width
                dp[i][j] = min(dp[i][k]+dp[k][j]+values[i]*values[k]*values[j]
                               for k in range(i+1, j))
        return dp[0][-1]
