from typing import List


class Solution:
    def minCapability(self, nums: List[int], k: int) -> int:
        def feasible(limit):
            # Taking the earliest affordable house leaves the longest suffix.
            i = count = 0
            while i < len(nums):
                if nums[i] <= limit:
                    count += 1
                    if count == k:
                        return True
                    i += 2
                else:
                    i += 1
            return False

        lo, hi = min(nums), max(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
