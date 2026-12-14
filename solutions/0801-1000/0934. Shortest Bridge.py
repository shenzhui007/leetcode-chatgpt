from collections import deque
from typing import List


class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:
        n = len(grid)
        start = next((r, c) for r in range(n) for c in range(n) if grid[r][c])
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        def neighbors(r, c):
            for dr, dc in directions:
                x, y = r + dr, c + dc
                if 0 <= x < n and 0 <= y < n:
                    yield x, y

        island = {start}
        stack = [start]
        while stack:
            r, c = stack.pop()
            for x, y in neighbors(r, c):
                if grid[x][y] and (x, y) not in island:
                    island.add((x, y))
                    stack.append((x, y))

        queue = deque((r, c, 0) for r, c in island)
        seen = set(island)
        while queue:
            r, c, distance = queue.popleft()
            for x, y in neighbors(r, c):
                if (x, y) in seen:
                    continue
                if grid[x][y]:
                    return distance
                seen.add((x, y))
                queue.append((x, y, distance + 1))
        return -1
