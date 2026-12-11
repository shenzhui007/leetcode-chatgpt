from typing import List

class Solution:
    def stoneGameVI(self, aliceValues: List[int], bobValues: List[int]) -> int:
        stones = sorted(zip(aliceValues, bobValues), key=sum, reverse=True)
        difference = sum(a if i % 2 == 0 else -b for i, (a, b) in enumerate(stones))
        return (difference > 0) - (difference < 0)
