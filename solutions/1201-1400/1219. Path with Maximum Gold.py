from typing import List


class Solution:
    def getMaximumGold(self, grid: List[List[int]]) -> int:
        m,n=len(grid),len(grid[0])

        def visit(r,c):
            value=grid[r][c]
            grid[r][c]=0
            best=0
            for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                x,y=r+dr,c+dc
                if 0<=x<m and 0<=y<n and grid[x][y]:
                    best=max(best,visit(x,y))
            grid[r][c]=value
            return value+best

        return max((visit(r,c) for r in range(m) for c in range(n) if grid[r][c]),default=0)
