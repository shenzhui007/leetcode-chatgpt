from typing import List

class Solution:
    def minDays(self, grid: List[List[int]]) -> int:
        land = {(i, j) for i, row in enumerate(grid) for j, value in enumerate(row) if value}

        def connected_without(skipped=None):
            start = next((cell for cell in land if cell != skipped), None)
            if start is None:
                return False
            visited = {start}
            stack = [start]
            while stack:
                x, y = stack.pop()
                for neighbor in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                    if neighbor != skipped and neighbor in land and neighbor not in visited:
                        visited.add(neighbor)
                        stack.append(neighbor)
            return len(visited) == len(land) - (skipped is not None)

        if not connected_without():
            return 0
        return 1 if any(not connected_without(cell) for cell in land) else 2
