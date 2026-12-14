from typing import List

class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]:
                nums[i] *= 2
                nums[i + 1] = 0
        destination = 0
        for value in nums:
            if value:
                nums[destination] = value
                destination += 1
        for i in range(destination, len(nums)):
            nums[i] = 0
        return nums
