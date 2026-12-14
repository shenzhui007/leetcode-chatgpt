from typing import List


class Solution:
    def peakValleyDifference(self, nums: List[int]) -> int:
        ans = 0
        for a, b, c in zip(nums, nums[1:], nums[2:]):
            if a < b > c:
                ans += b
            if a > b < c:
                ans -= b
        return ans
