from typing import List

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        width = len(grid[0])

        def count(rows):
            previous_heights = [0] * width
            previous_row = [0] * width
            total = 0
            for row in rows:
                heights = row[:]
                for column in range(1, width - 1):
                    if row[column] and previous_row[column]:
                        extra = min(previous_heights[column - 1], previous_heights[column + 1])
                        heights[column] += extra
                        total += extra
                previous_heights, previous_row = heights, row
            return total

        return count(grid) + count(reversed(grid))
