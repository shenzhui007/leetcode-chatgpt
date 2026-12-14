from typing import List

class Solution:
    def restoreMatrix(self, rowSum: List[int], colSum: List[int]) -> List[List[int]]:
        rows, cols = rowSum[:], colSum[:]
        matrix = [[0] * len(cols) for _ in rows]
        r = c = 0
        while r < len(rows) and c < len(cols):
            value = min(rows[r], cols[c])
            matrix[r][c] = value
            rows[r] -= value
            cols[c] -= value
            r, c = r + (rows[r] == 0), c + (cols[c] == 0)
        return matrix
