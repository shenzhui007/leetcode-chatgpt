from typing import List


class Solution:
    def maximumValueSum(self, board: List[List[int]]) -> int:
        from heapq import nlargest
        from itertools import combinations
        cells = []
        for i, row in enumerate(board):
            cells.extend(nlargest(3, ((x, i, j) for j, x in enumerate(row))))
        columns = {}
        for cell in cells:
            columns.setdefault(cell[2], []).append(cell)
        top = nlargest(11, (c for group in columns.values() for c in nlargest(3, group)))
        return max(a + b + c for (a, i, x), (b, j, y), (c, k, z) in combinations(top, 3)
                   if len({i, j, k}) == len({x, y, z}) == 3)
