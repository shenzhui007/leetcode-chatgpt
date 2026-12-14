class Solution:
    def interleaveCharacters(self, word1: str, word2: str, target: str) -> int:
        m, n = len(word1), len(word2)
        mod = 1000000007
        dp = [[0]*(n+1) for _ in range(m+1)]
        dp[0][0] = 1
        for c in target:
            nxt = [[0]*(n+1) for _ in range(m+1)]
            col = [0]*(n+1)
            for i, row in enumerate(dp):
                total = 0
                for j, v in enumerate(row):
                    if i and word1[i-1] == c:
                        nxt[i][j] += col[j]
                    if j and word2[j-1] == c:
                        nxt[i][j] += total
                    col[j] = (col[j]+v)%mod
                    total = (total+v)%mod
            dp = nxt
        return sum(sum(row[1:]) for row in dp[1:])%mod
