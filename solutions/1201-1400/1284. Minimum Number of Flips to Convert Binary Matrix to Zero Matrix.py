from collections import deque
from typing import List


class Solution:
    def minFlips(self, mat: List[List[int]]) -> int:
        m,n=len(mat),len(mat[0])
        start=0
        moves=[]
        for r in range(m):
            for c in range(n):
                start|=mat[r][c]<<(r*n+c)
                mask=0
                for dr,dc in ((0,0),(1,0),(-1,0),(0,1),(0,-1)):
                    x,y=r+dr,c+dc
                    if 0<=x<m and 0<=y<n:
                        mask|=1<<(x*n+y)
                moves.append(mask)
        queue=deque([(start,0)])
        seen={start}
        while queue:
            state,d=queue.popleft()
            if state==0:
                return d
            for move in moves:
                nxt=state^move
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append((nxt,d+1))
        return -1
