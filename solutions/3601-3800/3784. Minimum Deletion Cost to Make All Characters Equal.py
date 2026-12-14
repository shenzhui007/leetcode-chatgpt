from typing import List


class Solution:
    def minCost(self, s: str, cost: List[int]) -> int:
        from collections import Counter
        keep = Counter()
        for c, x in zip(s, cost):
            keep[c] += x
        return sum(cost)-max(keep.values())
