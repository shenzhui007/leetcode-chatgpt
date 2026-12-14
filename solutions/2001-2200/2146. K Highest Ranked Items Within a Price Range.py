from collections import deque
from typing import List

class Solution:
    def highestRankedKItems(self, grid: List[List[int]], pricing: List[int],
                            start: List[int], k: int) -> List[List[int]]:
        rows, cols = len(grid), len(grid[0])
        low, high = pricing
        origin = tuple(start)
        queue = deque([origin])
        visited = {origin}
        result = []
        while queue:
            layer = []
            for _ in range(len(queue)):
                row, col = queue.popleft()
                price = grid[row][col]
                if price > 1 and low <= price <= high:
                    layer.append((price, row, col))
                for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
                    nr, nc = row + dr, col + dc
                    if (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc]
                            and (nr, nc) not in visited):
                        visited.add((nr, nc))
                        queue.append((nr, nc))
            layer.sort()
            result.extend([row, col] for _, row, col in layer[:k - len(result)])
            if len(result) == k:
                break
        return result
