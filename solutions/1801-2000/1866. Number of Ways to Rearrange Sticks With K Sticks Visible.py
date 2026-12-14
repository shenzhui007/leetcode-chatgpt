class Solution:
    def rearrangeSticks(self, n: int, k: int) -> int:
        mod = 10**9 + 7
        dp = [1] + [0] * k
        for size in range(1, n + 1):
            for visible in range(min(size, k), 0, -1):
                dp[visible] = (dp[visible - 1] + (size - 1) * dp[visible]) % mod
            dp[0] = 0
        return dp[k]
