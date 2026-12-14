from typing import List


class Solution:
    def cyclicShift(self, n: int, grid: List[List[int]], rowShift: List[int], colShift: List[int]) -> List[List[int]]:
        result = [[0] * n for _ in range(n)]
        for i, row in enumerate(grid):
            for j, x in enumerate(row):
                c = (j - rowShift[i]) % n
                result[(i - colShift[c]) % n][c] = x
        return result
