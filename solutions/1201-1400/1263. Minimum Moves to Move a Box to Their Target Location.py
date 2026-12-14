from collections import deque
from typing import List


class Solution:
    def minPushBox(self, grid: List[List[str]]) -> int:
        m,n=len(grid),len(grid[0])
        for r,row in enumerate(grid):
            for c,value in enumerate(row):
                if value=="S":
                    player=(r,c)
                elif value=="B":
                    box=(r,c)
                elif value=="T":
                    target=(r,c)

        def free(r,c):
            return 0<=r<m and 0<=c<n and grid[r][c]!="#"

        start=(player,box)
        queue=deque([(0,start)])
        dist={start:0}
        while queue:
            cost,state=queue.popleft()
            if cost!=dist[state]:
                continue
            (r,c),(x,y)=state
            if (x,y)==target:
                return cost
            for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                a,b=r+dr,c+dc
                if not free(a,b):
                    continue
                push=(a,b)==(x,y)
                new_box=(a+dr,b+dc) if push else (x,y)
                if push and not free(*new_box):
                    continue
                nxt=((a,b),new_box)
                candidate=cost+push
                if candidate<dist.get(nxt,float("inf")):
                    dist[nxt]=candidate
                    if push:
                        queue.append((candidate,nxt))
                    else:
                        queue.appendleft((candidate,nxt))
        return -1
