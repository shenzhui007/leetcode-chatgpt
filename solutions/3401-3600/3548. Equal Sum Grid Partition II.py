from typing import List


class Solution:
    def canPartitionGrid(self, grid: List[List[int]]) -> bool:
        total = sum(map(sum, grid))

        def scan(rows):
            seen = set()
            prefix = 0
            for i, row in enumerate(rows[:-1]):
                prefix += sum(row)
                seen.update(row)
                diff = 2*prefix-total
                if diff == 0:
                    return True
                if i == 0 or len(row) == 1:
                    if diff in (rows[0][0], row[-1]):
                        return True
                elif diff in seen:
                    return True
            return False

        cols = list(zip(*grid))
        return any(scan(rows) for rows in (grid, grid[::-1], cols, cols[::-1]))
