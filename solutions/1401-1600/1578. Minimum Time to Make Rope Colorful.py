from typing import List

class Solution:
    def minCost(self, colors: str, neededTime: List[int]) -> int:
        removed = kept = 0
        previous = ''
        for color, cost in zip(colors, neededTime):
            if color == previous:
                removed += min(kept, cost)
                kept = max(kept, cost)
            else:
                kept = cost
                previous = color
        return removed
