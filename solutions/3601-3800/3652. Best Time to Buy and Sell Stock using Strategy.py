from typing import List


class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        from itertools import accumulate
        a = list(accumulate(prices, initial=0))
        b = list(accumulate((x*y for x, y in zip(prices, strategy)), initial=0))
        gain = 0
        for i in range(k, len(a)):
            gain = max(gain, a[i]-a[i-k//2]-b[i]+b[i-k])
        return b[-1]+gain
