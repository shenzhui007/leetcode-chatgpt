from typing import List


class Solution:
    def maxValue(self, nums: List[int]) -> List[int]:
        from itertools import accumulate
        suffix = list(accumulate(reversed(nums), min))[::-1]
        ans = []
        high = nums[0]
        for i, x in enumerate(nums):
            high = max(high, x)
            if i+1 == len(nums) or high <= suffix[i+1]:
                ans.extend([high]*(i+1-len(ans)))
        return ans
