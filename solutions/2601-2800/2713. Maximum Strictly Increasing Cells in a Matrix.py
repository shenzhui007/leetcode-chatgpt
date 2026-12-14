from collections import defaultdict
from typing import List


class Solution:
    def maxIncreasingCells(self, mat: List[List[int]]) -> int:
        groups = defaultdict(list)
        for i, row in enumerate(mat):
            for j, value in enumerate(row):
                groups[value].append((i, j))

        rows = [0] * len(mat)
        cols = [0] * len(mat[0])
        for value in sorted(groups):
            # Only smaller values may contribute to this group's paths.
            paths = [(i, j, 1 + max(rows[i], cols[j])) for i, j in groups[value]]
            for i, j, length in paths:
                rows[i] = max(rows[i], length)
                cols[j] = max(cols[j], length)
        return max(rows)
