from typing import List

class Solution:
    def containVirus(self, isInfected: List[List[int]]) -> int:
        g=isInfected
        m,n=len(g),len(g[0])
        walls=0
        while True:
            seen=set()
            components=[]
            for i in range(m):
                for j in range(n):
                    if g[i][j]!=1 or (i,j) in seen:
                        continue
                    seen.add((i,j))
                    cells=[(i,j)]
                    frontier=set()
                    border=0
                    for x,y in cells:
                        for a,b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                            if not (0<=a<m and 0<=b<n):
                                continue
                            if g[a][b]==0:
                                frontier.add((a,b))
                                border+=1
                            elif g[a][b]==1 and (a,b) not in seen:
                                seen.add((a,b))
                                cells.append((a,b))
                    components.append((cells,frontier,border))
            if not components:
                return walls
            k=max(range(len(components)),key=lambda i:len(components[i][1]))
            if not components[k][1]:
                return walls
            walls+=components[k][2]
            for i,(cells,frontier,_) in enumerate(components):
                for x,y in (cells if i==k else frontier):
                    g[x][y]=-1 if i==k else 1
