from typing import List


class Solution:
    def modifiedMatrix(self, matrix: List[List[int]]) -> List[List[int]]:
        maxima = [max(row[j] for row in matrix) for j in range(len(matrix[0]))]
        return [[maxima[j] if x == -1 else x for j, x in enumerate(row)] for row in matrix]
