from typing import List

class Solution:
    def orderOfLargestPlusSign(self, n: int, mines: List[List[int]]) -> int:
        g=[[n]*n for _ in range(n)]
        for x,y in mines:
            g[x][y]=0
        for i in range(n):
            l=r=u=d=0
            for j in range(n):
                t=n-1-j
                l=l+1 if g[i][j] else 0
                r=r+1 if g[i][t] else 0
                u=u+1 if g[j][i] else 0
                d=d+1 if g[t][i] else 0
                g[i][j]=min(g[i][j],l)
                g[i][t]=min(g[i][t],r)
                g[j][i]=min(g[j][i],u)
                g[t][i]=min(g[t][i],d)
        return max(map(max,g))
