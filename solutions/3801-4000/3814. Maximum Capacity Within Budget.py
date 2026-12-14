from typing import List


class Solution:
    def maxCapacity(self, costs: List[int], capacity: List[int], budget: int) -> int:
        from bisect import bisect_left
        prices, best = [], [0]
        ans = 0
        for x, v in sorted(zip(costs, capacity)):
            if x >= budget:
                break
            ans = max(ans, v+best[bisect_left(prices, budget-x)])
            prices.append(x)
            best.append(max(best[-1], v))
        return ans
