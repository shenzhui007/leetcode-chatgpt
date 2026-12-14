from typing import List


class Solution:
    def minPrice(self, prices: List[int], discounts: List[int]) -> float:
        pairs = zip(sorted(prices, reverse=True), sorted(discounts, reverse=True))
        return (100 * sum(prices) - sum(p * d for p, d in pairs)) / 100
