from collections import deque
from typing import List


class Solution:
    def maxDistance(self, grid: List[List[int]]) -> int:
        n=len(grid)
        queue=deque((r,c) for r in range(n) for c in range(n) if grid[r][c])
        if not queue or len(queue)==n*n:
            return -1
        distance=-1
        while queue:
            distance+=1
            for _ in range(len(queue)):
                r,c=queue.popleft()
                for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                    x,y=r+dr,c+dc
                    if 0<=x<n and 0<=y<n and grid[x][y]==0:
                        grid[x][y]=1
                        queue.append((x,y))
        return distance
