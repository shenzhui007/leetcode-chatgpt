from typing import List

class Solution:
    def latestDayToCross(self, row: int, col: int, cells: List[List[int]]) -> int:
        n = row*col
        parent = list(range(n+2))
        size = [1]*(n+2)
        land = [False]*n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a,b):
            a,b = find(a),find(b)
            if a != b:
                if size[a] < size[b]:
                    a,b = b,a
                parent[b] = a
                size[a] += size[b]

        for day in range(n-1,-1,-1):
            r,c = cells[day]
            r,c = r-1,c-1
            node = r*col+c
            land[node] = True
            if r == 0:
                union(node,n)
            if r == row-1:
                union(node,n+1)
            for dr,dc in ((0,1),(0,-1),(1,0),(-1,0)):
                y,x = r+dr,c+dc
                if 0 <= y < row and 0 <= x < col and land[y*col+x]:
                    union(node,y*col+x)
            if find(n) == find(n+1):
                return day
        return 0
