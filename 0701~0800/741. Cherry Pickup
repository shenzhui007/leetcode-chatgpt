from typing import List

class Solution:
    def cherryPickup(self, grid: List[List[int]]) -> int:
        n=len(grid)
        dp={(0,0):grid[0][0]}
        for t in range(1,2*n-1):
            nxt={}
            for i in range(max(0,t-n+1),min(n,t+1)):
                if grid[i][t-i]==-1:
                    continue
                for j in range(i,min(n,t+1)):
                    if grid[j][t-j]==-1:
                        continue
                    best=max(dp.get(tuple(sorted((a,b))),-1)
                             for a in (i-1,i) for b in (j-1,j))
                    if best>=0:
                        nxt[i,j]=best+grid[i][t-i]+(grid[j][t-j] if i!=j else 0)
            dp=nxt
        return max(0,dp.get((n-1,n-1),0))
