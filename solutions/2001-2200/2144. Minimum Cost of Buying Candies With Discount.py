from typing import List

class Solution:
    def minimumCost(self, cost: List[int]) -> int:
        return sum(price for i, price in enumerate(sorted(cost, reverse=True)) if i % 3 != 2)
