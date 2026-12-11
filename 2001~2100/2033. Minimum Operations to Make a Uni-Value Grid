from typing import List

class Solution:
    def minOperations(self, grid: List[List[int]], x: int) -> int:
        values = sorted(v for row in grid for v in row)
        median = values[len(values)//2]
        if any((v-median)%x for v in values):
            return -1
        return sum(abs(v-median)//x for v in values)
