from typing import List


class Solution:
    def maximumProfit(self, prices: List[int], k: int) -> int:
        flat = [0]*(k+1)
        long = [float("-inf")]*(k+1)
        short = long.copy()
        for p in prices:
            for i in range(k, 0, -1):
                flat[i] = max(flat[i], long[i]+p, short[i]-p)
                long[i] = max(long[i], flat[i-1]-p)
                short[i] = max(short[i], flat[i-1]+p)
        return flat[k]
