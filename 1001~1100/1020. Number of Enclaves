from collections import deque
from typing import List


class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        queue = deque()

        def visit(r, c):
            if grid[r][c]:
                grid[r][c] = 0
                queue.append((r, c))

        for r in range(m):
            visit(r, 0)
            visit(r, n-1)
        for c in range(n):
            visit(0, c)
            visit(m-1, c)
        while queue:
            r, c = queue.popleft()
            for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
                x, y = r+dr, c+dc
                if 0 <= x < m and 0 <= y < n:
                    visit(x, y)
        return sum(map(sum, grid))
