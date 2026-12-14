from collections import deque
from typing import List


class Solution:
    def shortestPath(self, grid: List[List[int]], k: int) -> int:
        m,n=len(grid),len(grid[0])
        if k>=m+n-2:
            return m+n-2
        best=[[-1]*n for _ in range(m)]
        best[0][0]=k
        queue=deque([(0,0,k,0)])
        while queue:
            r,c,left,d=queue.popleft()
            if (r,c)==(m-1,n-1):
                return d
            for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                x,y=r+dr,c+dc
                if 0<=x<m and 0<=y<n:
                    remaining=left-grid[x][y]
                    if remaining>=0 and remaining>best[x][y]:
                        best[x][y]=remaining
                        queue.append((x,y,remaining,d+1))
        return -1
