from typing import List

class Solution:
    def connectTwoGroups(self, cost: List[List[int]]) -> int:
        cols = len(cost[0])
        full = (1 << cols) - 1
        cheapest = [min(col) for col in zip(*cost)]
        infinity = float('inf')
        previous = [0] + [infinity] * full
        for row in cost:
            current = [infinity] * (full + 1)
            for mask, total in enumerate(previous):
                if total < infinity:
                    for col, price in enumerate(row):
                        covered = mask | (1 << col)
                        current[covered] = min(current[covered], total + price)
            previous = current
        return min(total + sum(price for col, price in enumerate(cheapest) if not mask & (1 << col))
                   for mask, total in enumerate(previous))
