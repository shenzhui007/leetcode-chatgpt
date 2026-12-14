from typing import List


class Solution:
    def colorGrid(self, n: int, m: int, sources: List[List[int]]) -> List[List[int]]:
        from collections import deque
        grid = [[0]*m for _ in range(n)]
        q = deque()
        for i, j, c in sorted(sources, key=lambda a: -a[2]):
            grid[i][j] = c
            q.append((i, j))
        while q:
            i, j = q.popleft()
            for x, y in ((i-1,j), (i+1,j), (i,j-1), (i,j+1)):
                if 0 <= x < n and 0 <= y < m and not grid[x][y]:
                    grid[x][y] = grid[i][j]
                    q.append((x, y))
        return grid
