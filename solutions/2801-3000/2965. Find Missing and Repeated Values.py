from typing import List


class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        size = len(grid) ** 2
        delta = -size * (size + 1) // 2
        squares = -size * (size + 1) * (2 * size + 1) // 6
        for row in grid:
            for x in row:
                delta += x
                squares += x * x
        # delta = repeated - missing, squares / delta = repeated + missing.
        repeated = (squares // delta + delta) // 2
        return [repeated, repeated - delta]
