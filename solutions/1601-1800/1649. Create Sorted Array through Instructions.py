from typing import List

class Solution:
    def createSortedArray(self, instructions: List[int]) -> int:
        limit = max(instructions)
        counts = [0] * (limit + 1)

        def prefix(value):
            total = 0
            while value:
                total += counts[value]
                value -= value & -value
            return total

        cost = 0
        for inserted, value in enumerate(instructions):
            cost += min(prefix(value - 1), inserted - prefix(value))
            while value <= limit:
                counts[value] += 1
                value += value & -value
        return cost % (10**9 + 7)
