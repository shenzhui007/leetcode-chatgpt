from typing import List


class Solution:
    def allCellsDistOrder(self, rows: int, cols: int, rCenter: int, cCenter: int) -> List[List[int]]:
        buckets = [[] for _ in range(rows+cols-1)]
        for r in range(rows):
            for c in range(cols):
                distance = abs(r-rCenter) + abs(c-cCenter)
                buckets[distance].append([r, c])
        return [cell for bucket in buckets for cell in bucket]
