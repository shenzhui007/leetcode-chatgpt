from typing import List


class Solution:
    def minStepsToTarget(self, grid: List[List[int]], target: List[int]) -> int:
        from collections import deque
        m, n = len(grid), len(grid[0])
        q = deque([(*target, 0)])
        seen = {tuple(target)}
        moves = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        while q:
            i, j, d = q.popleft()
            for bit, (a, b) in enumerate(moves):
                if not grid[i][j] & (1 << bit):
                    continue
                x, y = i + a, j + b
                if not (0 <= x < m and 0 <= y < n):
                    return d + 1
                if (x, y) not in seen:
                    seen.add((x, y))
                    q.append((x, y, d + 1))
        return -1
