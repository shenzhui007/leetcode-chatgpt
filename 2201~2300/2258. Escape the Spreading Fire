from collections import deque
from typing import List

class Solution:
    def maximumMinutes(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        limit = rows * cols
        destination = (rows - 1, cols - 1)
        moves = ((-1, 0), (1, 0), (0, -1), (0, 1))

        fire = [[float('inf')] * cols for _ in range(rows)]
        queue = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fire[r][c] = 0
                    queue.append((r, c))
        while queue:
            r, c = queue.popleft()
            for dr, dc in moves:
                y, x = r + dr, c + dc
                if (0 <= y < rows and 0 <= x < cols and grid[y][x] != 2
                        and fire[y][x] == float('inf')):
                    fire[y][x] = fire[r][c] + 1
                    queue.append((y, x))

        def reachable(wait):
            if wait >= fire[0][0]:
                return False
            seen = {(0, 0)}
            queue = deque([(0, 0)])
            time = wait
            while queue:
                time += 1
                for _ in range(len(queue)):
                    r, c = queue.popleft()
                    for dr, dc in moves:
                        y, x = r + dr, c + dc
                        if not (0 <= y < rows and 0 <= x < cols and grid[y][x] == 0):
                            continue
                        if (y, x) == destination and time <= fire[y][x]:
                            return True
                        if (y, x) not in seen and time < fire[y][x]:
                            seen.add((y, x))
                            queue.append((y, x))
            return False

        low, high = -1, limit
        while low < high:
            wait = (low + high + 1) // 2
            if reachable(wait):
                low = wait
            else:
                high = wait - 1
        return 10**9 if low == limit else low
