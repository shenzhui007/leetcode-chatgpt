from typing import List


class Solution:
    def maxScore(self, nums: List[int]) -> int:
        from math import gcd, lcm
        best = gcd(*nums) * lcm(*nums)
        for i in range(len(nums)):
            rest = nums[:i] + nums[i + 1:]
            best = max(best, gcd(*rest) * lcm(*rest))
        return best
