from typing import List

class Solution:
    def deleteGreatestValue(self, grid: List[List[int]]) -> int:
        rows = [sorted(row) for row in grid]
        return sum(map(max, zip(*rows)))
