from typing import List


class Solution:
    def subarraySum(self, nums: List[int]) -> int:
        from itertools import accumulate
        p = list(accumulate(nums, initial=0))
        return sum(p[i+1] - p[max(0, i-x)] for i, x in enumerate(nums))
