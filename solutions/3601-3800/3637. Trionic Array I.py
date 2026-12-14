from typing import List


class Solution:
    def isTrionic(self, nums: List[int]) -> bool:
        i = 0
        for sign in (1, -1, 1):
            start = i
            while i+1 < len(nums) and sign*(nums[i+1]-nums[i]) > 0:
                i += 1
            if start == i:
                return False
        return i == len(nums)-1
