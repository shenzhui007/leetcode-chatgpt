class Solution:
    def longestPalindromicSubsequence(self, s: str, k: int) -> int:
        n = len(s)
        dp = [[0]*(k+1) for _ in s]
        for i in range(n-1, -1, -1):
            prev = [0]*(k+1)
            dp[i] = [1]*(k+1)
            for j in range(i+1, n):
                d = abs(ord(s[i])-ord(s[j]))
                d = min(d, 26-d)
                row = list(map(max, dp[j], dp[j-1]))
                for t in range(d, k+1):
                    row[t] = max(row[t], 2 + prev[t-d])
                prev, dp[j] = dp[j], row
        return dp[-1][k]
