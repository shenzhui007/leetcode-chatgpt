from typing import List


class Solution:
    def isMiddleElementUnique(self, nums: List[int]) -> bool:
        return nums.count(nums[len(nums)//2]) == 1
