from typing import List


class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        from bisect import bisect_right
        coins.sort()
        ends = []
        prefix = [0]
        for a, b, c in coins:
            ends.append(b)
            prefix.append(prefix[-1] + (b-a+1)*c)

        def count(x):
            i = bisect_right(ends, x)
            total = prefix[i]
            if i < len(coins):
                a, b, c = coins[i]
                total += max(0, x-a+1)*c
            return total

        return max(count(x)-count(x-k) for a, b, c in coins for x in (a+k-1, b))
