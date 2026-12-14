from typing import List

class Solution:
    def minCost(self, startPos: List[int], homePos: List[int],
                rowCosts: List[int], colCosts: List[int]) -> int:
        def cost(start, end, prices):
            step = 1 if end >= start else -1
            return sum(prices[i] for i in range(start + step, end + step, step))

        return cost(startPos[0], homePos[0], rowCosts) + cost(startPos[1], homePos[1], colCosts)
