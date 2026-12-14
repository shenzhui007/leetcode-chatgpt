from typing import List

class Solution:
    def minimumReplacement(self, nums: List[int]) -> int:
        bound = nums[-1]
        replacements = 0
        for i in range(len(nums) - 2, -1, -1):
            value = nums[i]
            parts = (value + bound - 1) // bound
            replacements += parts - 1
            bound = value // parts
        return replacements
