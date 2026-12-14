class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        return min(x*costBoth+max(0, need1-x)*cost1+max(0, need2-x)*cost2
                   for x in (0, need1, need2))
