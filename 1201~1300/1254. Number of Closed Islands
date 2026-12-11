from typing import List


class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:
        m,n=len(grid),len(grid[0])
        answer=0
        for r in range(m):
            for c in range(n):
                if grid[r][c]:
                    continue
                grid[r][c]=1
                stack=[(r,c)]
                closed=True
                while stack:
                    x,y=stack.pop()
                    if x in (0,m-1) or y in (0,n-1):
                        closed=False
                    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                        a,b=x+dx,y+dy
                        if 0<=a<m and 0<=b<n and grid[a][b]==0:
                            grid[a][b]=1
                            stack.append((a,b))
                answer+=closed
        return answer
