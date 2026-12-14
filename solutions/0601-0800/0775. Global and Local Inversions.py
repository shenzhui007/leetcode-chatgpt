from typing import List

class Solution:
    def isIdealPermutation(self, nums: List[int]) -> bool:
        max_val = -1
        
        for i in range(len(nums) - 2):
            max_val = max(max_val, nums[i])
            if max_val > nums[i + 2]:
                return False
        
        return True
