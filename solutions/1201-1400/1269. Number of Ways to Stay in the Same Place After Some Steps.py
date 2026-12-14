class Solution:
    def numWays(self, steps: int, arrLen: int) -> int:
        mod=10**9+7
        width=min(arrLen,steps//2+1)
        dp=[1]+[0]*(width-1)
        for _ in range(steps):
            nxt=[0]*width
            for i in range(width):
                nxt[i]=(dp[i]+(dp[i-1] if i else 0)+(dp[i+1] if i+1<width else 0))%mod
            dp=nxt
        return dp[0]
