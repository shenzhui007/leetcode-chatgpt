from typing import List


class Solution:
    def sumOfGoodNumbers(self, nums: List[int], k: int) -> int:
        return sum(x for i, x in enumerate(nums)
                   if (i < k or nums[i-k] < x) and (i+k >= len(nums) or nums[i+k] < x))
