class Solution:
    def kInversePairs(self, n: int, k: int) -> int:
        mod = 10**9 + 7
        if k > n * (n - 1) // 2:
            return 0
        dp = [1] + [0] * k
        for i in range(2, n + 1):
            nxt = [0] * (k + 1)
            window = 0
            for j in range(min(k, i * (i - 1) // 2) + 1):
                window += dp[j]
                if j >= i:
                    window -= dp[j-i]
                window %= mod
                nxt[j] = window
            dp = nxt
        return dp[k]
