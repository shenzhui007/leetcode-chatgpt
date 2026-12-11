from itertools import combinations
from typing import List

class Solution:
    def maximumRows(self, matrix: List[List[int]], numSelect: int) -> int:
        masks = [sum(value << i for i, value in enumerate(row)) for row in matrix]
        best = 0
        for columns in combinations(range(len(matrix[0])), numSelect):
            selected = sum(1 << col for col in columns)
            covered = sum(row & selected == row for row in masks)
            best = max(best, covered)
        return best
