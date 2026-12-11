class Solution:
    def new21Game(self, n: int, k: int, maxPts: int) -> float:
        if k == 0 or n >= k - 1 + maxPts:
            return 1.0

        dp = [0.0] * (n + 1)
        dp[0] = window = 1.0
        terminal = 0.0
        for points in range(1, n + 1):
            dp[points] = window / maxPts
            if points < k:
                window += dp[points]
            else:
                terminal += dp[points]
            expired = points - maxPts
            if 0 <= expired < k:
                window -= dp[expired]
        return min(1.0, max(0.0, terminal))
