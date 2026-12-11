from typing import List

class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        result = prices[:]
        pending = []
        for i, price in enumerate(prices):
            while pending and prices[pending[-1]] >= price:
                result[pending.pop()] -= price
            pending.append(i)
        return result
