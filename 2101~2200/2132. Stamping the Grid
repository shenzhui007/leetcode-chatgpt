from typing import List

class Solution:
    def possibleToStamp(self, grid: List[List[int]], stampHeight: int, stampWidth: int) -> bool:
        height, width = len(grid), len(grid[0])
        occupied = [[0] * (width + 1) for _ in range(height + 1)]
        coverage = [[0] * (width + 1) for _ in range(height + 1)]
        for row in range(height):
            row_sum = 0
            for col in range(width):
                row_sum += grid[row][col]
                occupied[row + 1][col + 1] = occupied[row][col + 1] + row_sum

        for top in range(height - stampHeight + 1):
            bottom = top + stampHeight
            for left in range(width - stampWidth + 1):
                right = left + stampWidth
                cells = occupied[bottom][right] - occupied[top][right]
                cells -= occupied[bottom][left] - occupied[top][left]
                if cells == 0:
                    coverage[top][left] += 1
                    coverage[top][right] -= 1
                    coverage[bottom][left] -= 1
                    coverage[bottom][right] += 1

        for row in range(height):
            row_sum = 0
            for col in range(width):
                row_sum += coverage[row][col]
                coverage[row][col] = row_sum + (coverage[row - 1][col] if row else 0)
                if grid[row][col] == 0 and coverage[row][col] == 0:
                    return False
        return True
