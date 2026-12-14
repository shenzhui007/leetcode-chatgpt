from typing import List


class Solution:
    def minimizeMax(self, nums: List[int], p: int) -> int:
        if p == 0:
            return 0
        values = sorted(nums)

        def feasible(limit):
            count = i = 0
            while i + 1 < len(values):
                if values[i + 1] - values[i] <= limit:
                    count += 1
                    if count == p:
                        return True
                    i += 2
                else:
                    i += 1
            return False

        lo, hi = 0, values[-1] - values[0]
        while lo < hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
