from typing import List


class Solution:
    def maxRatings(self, units: List[List[int]]) -> int:
        from heapq import nsmallest
        if len(units[0]) == 1:
            return sum(row[0] for row in units)
        pairs = [nsmallest(2, row) for row in units]
        second = [b for a, b in pairs]
        return sum(second)-min(second)+min(pairs)[0]
