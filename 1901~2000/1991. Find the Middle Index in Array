from typing import List

class Solution:
    def findMiddleIndex(self, nums: List[int]) -> int:
        right = sum(nums)
        left = 0
        for i,x in enumerate(nums):
            right -= x
            if left == right:
                return i
            left += x
        return -1
