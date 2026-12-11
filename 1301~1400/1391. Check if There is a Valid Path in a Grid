from typing import List

class Solution:
    def hasValidPath(self, grid: List[List[int]]) -> bool:
        road={1:{(0,-1),(0,1)},2:{(-1,0),(1,0)},3:{(0,-1),(1,0)},
              4:{(0,1),(1,0)},5:{(0,-1),(-1,0)},6:{(0,1),(-1,0)}}
        m,n=len(grid),len(grid[0])
        stack=[(0,0)]
        seen={(0,0)}
        while stack:
            i,j=stack.pop()
            if (i,j)==(m-1,n-1):
                return True
            for di,dj in road[grid[i][j]]:
                a,b=i+di,j+dj
                if 0<=a<m and 0<=b<n and (a,b) not in seen and (-di,-dj) in road[grid[a][b]]:
                    seen.add((a,b))
                    stack.append((a,b))
        return False
