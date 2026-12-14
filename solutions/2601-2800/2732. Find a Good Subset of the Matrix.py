from typing import List


class Solution:
    def goodSubsetofBinaryMatrix(self, grid: List[List[int]]) -> List[int]:
        seen = {}
        for i, row in enumerate(grid):
            mask = sum(bit << j for j, bit in enumerate(row))
            if not mask:
                return [i]
            if mask in seen:
                continue
            for other, j in seen.items():
                if mask & other == 0:
                    return [j, i]
            seen[mask] = i
        return []
