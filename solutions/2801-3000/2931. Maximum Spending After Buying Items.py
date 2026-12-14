from heapq import merge
from typing import List


class Solution:
    def maxSpending(self, values: List[List[int]]) -> int:
        # Each shop offers items in increasing order of value.
        prices = merge(*(reversed(row) for row in values))
        return sum(day * price for day, price in enumerate(prices, 1))
