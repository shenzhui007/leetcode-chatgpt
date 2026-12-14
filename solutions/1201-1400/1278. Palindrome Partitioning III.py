class Solution:
    def palindromePartition(self, s: str, k: int) -> int:
        n=len(s)
        cost=[[0]*n for _ in s]
        for length in range(2,n+1):
            for i in range(n-length+1):
                j=i+length-1
                cost[i][j]=(s[i]!=s[j])+(cost[i+1][j-1] if length>2 else 0)
        dp=[0]+[float("inf")]*n
        for parts in range(1,k+1):
            nxt=[float("inf")]*(n+1)
            for end in range(parts,n+1):
                nxt[end]=min(dp[start]+cost[start][end-1] for start in range(parts-1,end))
            dp=nxt
        return dp[n]
