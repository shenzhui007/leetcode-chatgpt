from typing import List


class Solution:
    def maxPairStrength(self, nums: List[int]) -> int:
        from math import gcd
        return max(x*y//gcd(x,y)**2 for i, x in enumerate(nums) for y in nums[:i])
