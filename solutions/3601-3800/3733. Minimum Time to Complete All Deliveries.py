from typing import List


class Solution:
    def minimumTime(self, d: List[int], r: List[int]) -> int:
        from math import lcm
        both = lcm(*r)
        lo, hi = 0, 2*sum(d)
        while lo < hi:
            t = (lo+hi)//2
            if t-t//both >= sum(d) and all(t-t//b >= a for a, b in zip(d, r)):
                hi = t
            else:
                lo = t+1
        return lo
