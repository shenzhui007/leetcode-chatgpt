class Solution:
    def countWinningSequences(self, s: str) -> int:
        mod = 1000000007
        n = len(s)
        dp = [[0] * (2*n + 1) for _ in range(3)]
        for i, ch in enumerate(s):
            a = "FWE".index(ch)
            nxt = [[0] * (2*n + 1) for _ in range(3)]
            for b in range(3):
                shift = (b - a + 1) % 3 - 1
                p, q = dp[b - 1], dp[b - 2]
                if i == 0:
                    nxt[b][n + shift] = 1
                else:
                    for j in range(n - i, n + i + 1):
                        nxt[b][j + shift] = (p[j] + q[j]) % mod
            dp = nxt
        return sum(sum(row[n + 1:]) for row in dp) % mod
