from typing import List

class Solution:
    def intersection(self, nums: List[List[int]]) -> List[int]:
        common = set(nums[0])
        for i in range(1, len(nums)):
            common.intersection_update(nums[i])
        return sorted(common)
