class Solution:
    def numPermsDISequence(self, s: str) -> int:
        mod = 10**9 + 7
        # dp[j]: permutations whose last value has rank j.
        dp = [1]
        for char in s:
            m = len(dp)
            nxt = [0] * (m + 1)
            running = 0
            if char == "I":
                for j in range(1, m + 1):
                    running = (running + dp[j - 1]) % mod
                    nxt[j] = running
            else:
                for j in range(m - 1, -1, -1):
                    running = (running + dp[j]) % mod
                    nxt[j] = running
            dp = nxt
        return sum(dp) % mod
