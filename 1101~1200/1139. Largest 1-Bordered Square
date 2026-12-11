from typing import List


class Solution:
    def largest1BorderedSquare(self, grid: List[List[int]]) -> int:
        m,n = len(grid),len(grid[0])
        left = [[0]*(n+1) for _ in range(m+1)]
        up = [[0]*(n+1) for _ in range(m+1)]
        best=0
        for r in range(1,m+1):
            for c in range(1,n+1):
                if grid[r-1][c-1]:
                    left[r][c]=left[r][c-1]+1
                    up[r][c]=up[r-1][c]+1
                    for size in range(min(left[r][c],up[r][c]),best,-1):
                        if left[r-size+1][c]>=size and up[r][c-size+1]>=size:
                            best=size
                            break
        return best*best
