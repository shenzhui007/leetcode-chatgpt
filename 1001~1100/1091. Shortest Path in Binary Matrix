from collections import deque
from typing import List


class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if grid[0][0] or grid[-1][-1]:
            return -1
        grid[0][0] = 1
        queue = deque([(0,0,1)])
        while queue:
            r,c,distance = queue.popleft()
            if r == c == n-1:
                return distance
            for dr in (-1,0,1):
                for dc in (-1,0,1):
                    x,y = r+dr,c+dc
                    if 0<=x<n and 0<=y<n and grid[x][y]==0:
                        grid[x][y] = 1
                        queue.append((x,y,distance+1))
        return -1
