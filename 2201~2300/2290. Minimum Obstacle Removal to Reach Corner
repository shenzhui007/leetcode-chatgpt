from collections import deque
from typing import List

class Solution:
    def minimumObstacles(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        dist = [[rows * cols] * cols for _ in range(rows)]
        dist[0][0] = 0
        queue = deque([(0, 0, 0)])
        while queue:
            row, col, cost = queue.popleft()
            if cost != dist[row][col]:
                continue
            if row == rows - 1 and col == cols - 1:
                return cost
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                r, c = row + dr, col + dc
                if not (0 <= r < rows and 0 <= c < cols):
                    continue
                weight = grid[r][c]
                candidate = cost + weight
                if candidate < dist[r][c]:
                    dist[r][c] = candidate
                    if weight:
                        queue.append((r, c, candidate))
                    else:
                        queue.appendleft((r, c, candidate))
