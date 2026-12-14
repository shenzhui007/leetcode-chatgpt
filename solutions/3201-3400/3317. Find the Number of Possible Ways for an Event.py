class Solution:
    def numberOfWays(self, n: int, x: int, y: int) -> int:
        mod = 1000000007
        dp = [1] + [0] * min(n, x)
        for i in range(1, n + 1):
            for j in range(min(i, x), 0, -1):
                dp[j] = (j * dp[j] + (x - j + 1) * y * dp[j - 1]) % mod
            dp[0] = 0
        return sum(dp) % mod
