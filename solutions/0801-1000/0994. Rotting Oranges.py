from collections import deque
from typing import List


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        queue = deque()
        fresh = 0
        for r, row in enumerate(grid):
            for c, value in enumerate(row):
                if value == 2:
                    queue.append((r, c, 0))
                elif value == 1:
                    fresh += 1
        minutes = 0
        while queue and fresh:
            r, c, time = queue.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                x, y = r + dr, c + dc
                if 0 <= x < m and 0 <= y < n and grid[x][y] == 1:
                    grid[x][y] = 2
                    fresh -= 1
                    minutes = time + 1
                    queue.append((x, y, minutes))
        return minutes if fresh == 0 else -1
