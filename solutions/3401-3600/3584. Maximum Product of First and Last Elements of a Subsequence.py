from typing import List


class Solution:
    def maximumProduct(self, nums: List[int], m: int) -> int:
        lo = hi = nums[0]
        ans = float("-inf")
        for j in range(m-1, len(nums)):
            x = nums[j-m+1]
            lo = min(lo, x)
            hi = max(hi, x)
            ans = max(ans, lo*nums[j], hi*nums[j])
        return ans
