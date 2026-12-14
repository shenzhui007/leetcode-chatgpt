from typing import List


class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        before = mul = div = after = best = -10**18
        for x in nums:
            after = max(mul, div, after)+x
            mul = max(0, before, mul)+x*k
            div = max(0, before, div)+(x//k if x >= 0 else -((-x)//k))
            before = max(0, before)+x
            best = max(best, mul, div, after)
        return best
