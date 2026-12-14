from collections import deque
from typing import List


class Solution:
    def maximumSafenessFactor(self, grid: List[List[int]]) -> int:
        n = len(grid)
        distance = [[-1] * n for _ in range(n)]
        queue = deque()
        for i, row in enumerate(grid):
            for j, thief in enumerate(row):
                if thief:
                    distance[i][j] = 0
                    queue.append((i, j))

        def neighbors(i, j):
            for r, c in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= r < n and 0 <= c < n:
                    yield r, c

        while queue:
            i, j = queue.popleft()
            for r, c in neighbors(i, j):
                if distance[r][c] < 0:
                    distance[r][c] = distance[i][j] + 1
                    queue.append((r, c))

        # Adjacent distances differ by at most one, so a path loses at most one point.
        queue.append((0, 0, distance[0][0]))
        distance[0][0] = -1
        while queue:
            i, j, score = queue.popleft()
            if i == j == n - 1:
                return score
            for r, c in neighbors(i, j):
                d = distance[r][c]
                if d < 0:
                    continue
                distance[r][c] = -1
                if d >= score:
                    queue.appendleft((r, c, score))
                else:
                    queue.append((r, c, d))
