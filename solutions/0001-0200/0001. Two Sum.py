from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complements = {}
        for i, num in enumerate(nums):
            if num in complements:
                return [complements[num], i]
            complements[target - num] = i
        return []
