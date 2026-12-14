from typing import List


class Solution:
    def maxTotalValue(self, value: List[int], decay: List[int], m: int) -> int:
        lo, hi = 0, max(value)+1
        while lo+1 < hi:
            mid = (lo+hi)//2
            if sum((v-mid)//d+1 for v, d in zip(value, decay) if v >= mid) >= m:
                lo = mid
            else:
                hi = mid
        ans = m*lo
        for v, d in zip(value, decay):
            if v > lo:
                c = (v-lo-1)//d+1
                ans += c*(v-lo)-d*c*(c-1)//2
        return ans%1000000007
