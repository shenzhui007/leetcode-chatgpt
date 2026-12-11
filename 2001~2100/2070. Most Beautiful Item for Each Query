from bisect import bisect_right
from typing import List

class Solution:
    def maximumBeauty(self, items: List[List[int]], queries: List[int]) -> List[int]:
        items.sort()
        prices = []
        best = [0]
        for price, beauty in items:
            prices.append(price)
            best.append(max(best[-1], beauty))
        return [best[bisect_right(prices, budget)] for budget in queries]
