from typing import List

class Solution:
    def findPeakGrid(self, mat: List[List[int]]) -> List[int]:
        rows, cols = len(mat), len(mat[0])
        low, high = 0, cols - 1
        while low <= high:
            col = (low + high) // 2
            row = max(range(rows), key=lambda r: mat[r][col])
            value = mat[row][col]
            if col > 0 and mat[row][col - 1] > value:
                high = col - 1
            elif col + 1 < cols and mat[row][col + 1] > value:
                low = col + 1
            else:
                return [row, col]
