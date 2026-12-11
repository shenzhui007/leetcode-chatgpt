from typing import List

class Solution:
    def minimumLines(self, stockPrices: List[List[int]]) -> int:
        prices = sorted(stockPrices)
        if len(prices) < 2:
            return 0
        lines = 1
        previous_dx = prices[1][0] - prices[0][0]
        previous_dy = prices[1][1] - prices[0][1]
        for i in range(2, len(prices)):
            dx = prices[i][0] - prices[i - 1][0]
            dy = prices[i][1] - prices[i - 1][1]
            if previous_dx * dy != previous_dy * dx:
                lines += 1
            previous_dx, previous_dy = dx, dy
        return lines
