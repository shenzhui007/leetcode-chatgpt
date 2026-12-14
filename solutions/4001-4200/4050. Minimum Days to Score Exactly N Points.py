class Solution:
    def minDays(self, n: int) -> int:
        dp = [-1] + [2 * n] * n
        length = 1
        while (points := length * (length + 1) // 2) <= n:
            for score in range(points, n + 1):
                cost = dp[score - points] + length + 1
                if cost < dp[score]:
                    dp[score] = cost
            length += 1
        return dp[n]
