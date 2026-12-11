from bisect import bisect_left
from typing import List

class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        ordered = sorted(potions)
        return [len(ordered) - bisect_left(ordered, (success + power - 1) // power)
                for power in spells]
