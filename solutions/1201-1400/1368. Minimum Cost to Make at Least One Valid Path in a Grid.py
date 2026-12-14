from typing import List
from collections import deque

class Solution:
    def minCost(self, grid: List[List[int]]) -> int:
        m,n=len(grid),len(grid[0])
        dist=[[float('inf')]*n for _ in range(m)]
        dist[0][0]=0
        q=deque([(0,0,0)])
        dirs=((0,1),(0,-1),(1,0),(-1,0))
        while q:
            d,i,j=q.popleft()
            if d!=dist[i][j]:
                continue
            if (i,j)==(m-1,n-1):
                return d
            for k,(di,dj) in enumerate(dirs,1):
                a,b=i+di,j+dj
                w=(grid[i][j]!=k)
                if 0<=a<m and 0<=b<n and d+w<dist[a][b]:
                    dist[a][b]=d+w
                    if w:
                        q.append((d+w,a,b))
                    else:
                        q.appendleft((d,a,b))
