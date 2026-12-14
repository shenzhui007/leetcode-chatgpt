class Solution:
    def numMusicPlaylists(self, n: int, goal: int, k: int) -> int:
        mod = 10**9 + 7
        dp = [1] + [0] * n
        for _ in range(goal):
            nxt = [0] * (n + 1)
            for used, ways in enumerate(dp):
                if used < n:
                    nxt[used + 1] = (nxt[used + 1] + ways * (n - used)) % mod
                if used > k:
                    nxt[used] = (nxt[used] + ways * (used - k)) % mod
            dp = nxt
        return dp[n]
