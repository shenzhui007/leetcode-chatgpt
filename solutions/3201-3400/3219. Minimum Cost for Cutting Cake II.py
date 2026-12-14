from typing import List


class Solution:
    def minimumCost(self, m: int, n: int, horizontalCut: List[int], verticalCut: List[int]) -> int:
        cuts = [(x, 0) for x in horizontalCut] + [(x, 1) for x in verticalCut]
        pieces = [1, 1]
        total = 0
        for cost, axis in sorted(cuts, reverse=True):
            total += cost * pieces[1 - axis]
            pieces[axis] += 1
        return total
