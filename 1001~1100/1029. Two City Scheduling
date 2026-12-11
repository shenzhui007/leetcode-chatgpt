from typing import List


class Solution:
    def twoCitySchedCost(self, costs: List[List[int]]) -> int:
        ordered = sorted(costs, key=lambda c: c[0]-c[1])
        half = len(ordered) // 2
        return sum(c[0] if i < half else c[1] for i, c in enumerate(ordered))
