from typing import List


class Solution:
    def largestIsland(self, grid: List[List[int]]) -> int:
        n = len(grid)
        labels = [row[:] for row in grid]
        sizes = {0: 0}
        island_id = 2
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        for r in range(n):
            for c in range(n):
                if labels[r][c] != 1:
                    continue
                stack = [(r, c)]
                labels[r][c] = island_id
                size = 0
                while stack:
                    x, y = stack.pop()
                    size += 1
                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < n and 0 <= ny < n and labels[nx][ny] == 1:
                            labels[nx][ny] = island_id
                            stack.append((nx, ny))
                sizes[island_id] = size
                island_id += 1

        answer = max(sizes.values())
        for r in range(n):
            for c in range(n):
                if labels[r][c] != 0:
                    continue
                neighbors = {
                    labels[r + dr][c + dc]
                    for dr, dc in directions
                    if 0 <= r + dr < n and 0 <= c + dc < n
                }
                answer = max(answer, 1 + sum(sizes[label] for label in neighbors))
        return answer
