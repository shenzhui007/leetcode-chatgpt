from typing import List


class Solution:
    def maxDistance(self, side: int, points: List[List[int]], k: int) -> int:
        from bisect import bisect_left

        def position(x, y):
            if not y:
                return x
            if x == side:
                return side+y
            if y == side:
                return 3*side-x
            return 4*side-y

        p = sorted(position(x, y) for x, y in points)

        def possible(d):
            for start in p:
                last = start
                for _ in range(k-1):
                    j = bisect_left(p, last+d)
                    if j == len(p):
                        return False
                    last = p[j]
                if last+d <= start+4*side:
                    return True
            return False

        lo, hi = 0, side
        while lo < hi:
            mid = (lo+hi+1)//2
            if possible(mid):
                lo = mid
            else:
                hi = mid-1
        return lo
