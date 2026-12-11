from collections import deque
from typing import List


class Solution:
    def minimumMoves(self, grid: List[List[int]]) -> int:
        n=len(grid)
        start=(0,0,0)
        target=(n-1,n-2,0)
        queue=deque([(start,0)])
        seen={start}
        while queue:
            (r,c,vertical),moves=queue.popleft()
            if (r,c,vertical)==target:
                return moves
            options=[]
            if vertical==0:
                if c+2<n and grid[r][c+2]==0:
                    options.append((r,c+1,0))
                if r+1<n and grid[r+1][c]==grid[r+1][c+1]==0:
                    options.extend(((r+1,c,0),(r,c,1)))
            else:
                if r+2<n and grid[r+2][c]==0:
                    options.append((r+1,c,1))
                if c+1<n and grid[r][c+1]==grid[r+1][c+1]==0:
                    options.extend(((r,c+1,1),(r,c,0)))
            for state in options:
                if state not in seen:
                    seen.add(state)
                    queue.append((state,moves+1))
        return -1
