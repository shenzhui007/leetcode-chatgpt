from typing import List

class Solution:
    def numSpecial(self, mat: List[List[int]]) -> int:
        rows = [sum(row) for row in mat]
        cols = [sum(col) for col in zip(*mat)]
        return sum(rows[i] == 1 and cols[j] == 1 and value == 1
                   for i, row in enumerate(mat) for j, value in enumerate(row))
