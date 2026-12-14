from typing import List


class Solution:
    def minMergeCost(self, lists: List[List[int]]) -> int:
        from bisect import bisect_right
        n = len(lists)
        size = 1 << n
        values = sorted(set(x for row in lists for x in row))
        med = [0]*size
        dp = [0]*size
        for mask in range(1, size):
            rows = [lists[i] for i in range(n) if mask >> i & 1]
            length = sum(map(len, rows))
            lo, hi = 0, len(values)-1
            while lo < hi:
                mid = (lo+hi)//2
                if 2*sum(bisect_right(row, values[mid]) for row in rows) >= length:
                    hi = mid
                else:
                    lo = mid+1
            med[mask] = values[lo]
            if len(rows) > 1:
                best = float("inf")
                a = (mask-1) & mask
                while a > mask//2:
                    b = mask ^ a
                    best = min(best, dp[a]+dp[b]+abs(med[a]-med[b]))
                    a = (a-1) & mask
                dp[mask] = best+length
        return dp[-1]
