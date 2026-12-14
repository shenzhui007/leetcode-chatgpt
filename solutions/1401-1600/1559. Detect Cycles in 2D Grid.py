from typing import List

class Solution:
    def containsCycle(self, grid: List[List[str]]) -> bool:
        rows, cols = len(grid), len(grid[0])
        visited = [bytearray(cols) for _ in grid]
        directions = ((1, 0), (0, 1), (-1, 0), (0, -1))
        for row in range(rows):
            for col in range(cols):
                if visited[row][col]:
                    continue
                visited[row][col] = 1
                stack = [(row, col, -1)]
                letter = grid[row][col]
                while stack:
                    r, c, parent = stack.pop()
                    for direction, (dr, dc) in enumerate(directions):
                        if direction == parent:
                            continue
                        a, b = r + dr, c + dc
                        if 0 <= a < rows and 0 <= b < cols and grid[a][b] == letter:
                            if visited[a][b]:
                                return True
                            visited[a][b] = 1
                            stack.append((a, b, (direction + 2) % 4))
        return False
