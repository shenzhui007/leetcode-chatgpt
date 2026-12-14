from typing import List


class Solution:
    def countSubmatrices(self, grid: List[List[int]], k: int) -> int:
        width = len(grid[0])
        sums = [0] * width
        result = 0
        for row in grid:
            prefix = 0
            for j in range(width):
                prefix += row[j]
                sums[j] += prefix
                if sums[j] > k:
                    # Nonnegative entries rule out this column and all later ones.
                    width = j
                    break
            result += width
            if width == 0:
                break
        return result
