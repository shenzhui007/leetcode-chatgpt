from typing import List

class Solution:
    def maxProfit(self, inventory: List[int], orders: int) -> int:
        levels = sorted(inventory, reverse=True) + [0]
        profit = 0
        for width in range(1, len(levels)):
            top, bottom = levels[width - 1], levels[width]
            count = min(orders, width * (top - bottom))
            rounds, extra = divmod(count, width)
            profit += width * rounds * (2 * top - rounds + 1) // 2 + extra * (top - rounds)
            orders -= count
            if orders == 0:
                break
        return profit % (10**9 + 7)
