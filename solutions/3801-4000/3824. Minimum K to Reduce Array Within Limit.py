from typing import List


class Solution:
    def minimumK(self, nums: List[int]) -> int:
        lo, hi = 1, max(len(nums), max(nums))
        while lo < hi:
            k = (lo+hi)//2
            if sum((x+k-1)//k for x in nums) <= k*k:
                hi = k
            else:
                lo = k+1
        return lo
