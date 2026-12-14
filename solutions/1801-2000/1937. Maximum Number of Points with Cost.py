from typing import List

class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        dp = points[0][:]
        n = len(dp)
        for row in points[1:]:
            current = [0] * n
            best = float('-inf')
            for j in range(n):
                best = max(dp[j],best-1)
                current[j] = best + row[j]
            best = float('-inf')
            for j in range(n-1,-1,-1):
                best = max(dp[j],best-1)
                current[j] = max(current[j],best+row[j])
            dp = current
        return max(dp)
