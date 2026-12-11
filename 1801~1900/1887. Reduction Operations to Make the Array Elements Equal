from typing import List

class Solution:
    def reductionOperations(self, nums: List[int]) -> int:
        nums = sorted(nums)
        levels = answer = 0
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                levels += 1
            answer += levels
        return answer
