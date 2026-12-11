from typing import List


class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        n = len(matrix)
        dp = matrix[0][:]
        for row in matrix[1:]:
            nxt = []
            for c, value in enumerate(row):
                best = dp[c]
                if c:
                    best = min(best, dp[c - 1])
                if c + 1 < n:
                    best = min(best, dp[c + 1])
                nxt.append(value + best)
            dp = nxt
        return min(dp)
