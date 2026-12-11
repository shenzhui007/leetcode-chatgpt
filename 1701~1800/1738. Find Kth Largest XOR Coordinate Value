from heapq import heappush, heapreplace
from typing import List

class Solution:
    def kthLargestValue(self, matrix: List[List[int]], k: int) -> int:
        above = [0] * len(matrix[0])
        best = []
        for row in matrix:
            prefix = 0
            for col, value in enumerate(row):
                prefix ^= value
                above[col] ^= prefix
                coordinate = above[col]
                if len(best) < k:
                    heappush(best, coordinate)
                elif coordinate > best[0]:
                    heapreplace(best, coordinate)
        return best[0]
