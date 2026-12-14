class Solution:
    def numRollsToTarget(self, n: int, k: int, target: int) -> int:
        mod=10**9+7
        if target<n or target>n*k:
            return 0
        dp=[1]+[0]*target
        for _ in range(n):
            nxt=[0]*(target+1)
            window=0
            for s in range(1,target+1):
                window+=dp[s-1]
                if s>k:
                    window-=dp[s-k-1]
                window%=mod
                nxt[s]=window
            dp=nxt
        return dp[target]
