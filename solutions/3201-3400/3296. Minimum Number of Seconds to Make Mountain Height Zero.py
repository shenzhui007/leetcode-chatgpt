from typing import List


class Solution:
    def minNumberOfSeconds(self, mountainHeight: int, workerTimes: List[int]) -> int:
        from math import isqrt
        h = mountainHeight
        lo, hi = 0, min(workerTimes) * h * (h + 1) // 2
        while lo < hi:
            mid = (lo + hi) // 2
            done = 0
            for t in workerTimes:
                done += (isqrt(1 + 8 * (mid // t)) - 1) // 2
                if done >= h:
                    break
            if done >= h:
                hi = mid
            else:
                lo = mid + 1
        return lo
