from functools import lru_cache
from typing import List

class Solution:
    def maxTrailingZeros(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        @lru_cache(None)
        def factors(value):
            twos = fives = 0
            while value % 2 == 0:
                value //= 2
                twos += 1
            while value % 5 == 0:
                value //= 5
                fives += 1
            return twos, fives

        horizontal = [[(0, 0)] * (cols + 1) for _ in range(rows)]
        vertical = [[(0, 0)] * cols for _ in range(rows + 1)]
        for row in range(rows):
            for col in range(cols):
                two, five = factors(grid[row][col])
                left_two, left_five = horizontal[row][col]
                top_two, top_five = vertical[row][col]
                horizontal[row][col + 1] = (left_two + two, left_five + five)
                vertical[row + 1][col] = (top_two + two, top_five + five)

        best = 0
        for row in range(rows):
            for col in range(cols):
                left = horizontal[row][col + 1]
                row_total = horizontal[row][-1]
                earlier = horizontal[row][col]
                right = (row_total[0] - earlier[0], row_total[1] - earlier[1])

                top = vertical[row][col]
                col_total = vertical[-1][col]
                later = vertical[row + 1][col]
                bottom = (col_total[0] - later[0], col_total[1] - later[1])

                for horizontal_two, horizontal_five in (left, right):
                    for vertical_two, vertical_five in (top, bottom):
                        score = min(horizontal_two + vertical_two, horizontal_five + vertical_five)
                        best = max(best, score)
        return best
