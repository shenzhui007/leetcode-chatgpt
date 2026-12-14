from typing import List


class Solution:
    def maxSumDistinctTriplet(self, x: List[int], y: List[int]) -> int:
        from heapq import nlargest
        best = {}
        for a, b in zip(x, y):
            best[a] = max(best.get(a, b), b)
        return sum(nlargest(3, best.values())) if len(best) >= 3 else -1
