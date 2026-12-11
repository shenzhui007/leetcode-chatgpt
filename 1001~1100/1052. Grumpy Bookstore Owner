from typing import List


class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        base = sum(c for c,g in zip(customers,grumpy) if not g)
        gain = best = 0
        for i, (c,g) in enumerate(zip(customers,grumpy)):
            gain += c*g
            if i >= minutes:
                gain -= customers[i-minutes]*grumpy[i-minutes]
            best = max(best,gain)
        return base+best
