from collections import deque
from typing import List


class Solution:
    def shortestPathAllKeys(self, grid: List[str]) -> int:
        m, n = len(grid), len(grid[0])
        keys = {}
        for r, row in enumerate(grid):
            for c, char in enumerate(row):
                if char == "@":
                    start = (r, c, 0)
                elif char.islower():
                    keys[char] = 1 << len(keys)
        goal = (1 << len(keys)) - 1
        queue = deque([(*start, 0)])
        seen = {start}
        while queue:
            r, c, mask, steps = queue.popleft()
            if mask == goal:
                return steps
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                x, y = r + dr, c + dc
                if not (0 <= x < m and 0 <= y < n):
                    continue
                char = grid[x][y]
                if char == "#" or (char.isupper() and not mask & keys.get(char.lower(), 0)):
                    continue
                next_mask = mask | keys.get(char, 0)
                state = (x, y, next_mask)
                if state not in seen:
                    seen.add(state)
                    queue.append((*state, steps + 1))
        return -1
