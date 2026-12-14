from collections import Counter
from typing import List


class Solution:
    def minCost(self, basket1: List[int], basket2: List[int]) -> int:
        balance = Counter(basket1)
        balance.subtract(basket2)
        extra = []
        for cost, delta in balance.items():
            if delta % 2:
                return -1
            extra.extend([cost] * (abs(delta) // 2))

        # Pair small surpluses with large ones, optionally via the cheapest fruit.
        extra.sort()
        via_min = 2 * min(balance)
        return sum(min(cost, via_min) for cost in extra[:len(extra) // 2])
