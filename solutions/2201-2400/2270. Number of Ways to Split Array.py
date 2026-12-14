from typing import List

class Solution:
    def waysToSplitArray(self, nums: List[int]) -> int:
        total = sum(nums)
        prefix = answer = 0
        for i in range(len(nums) - 1):
            prefix += nums[i]
            answer += 2 * prefix >= total
        return answer
