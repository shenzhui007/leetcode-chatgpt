from typing import List


class Solution:
    def maxSum(self, grid: List[List[int]], limits: List[int], k: int) -> int:
        from heapq import nlargest
        values = (x for row, cap in zip(grid, limits) for x in nlargest(cap, row))
        return sum(nlargest(k, values))
