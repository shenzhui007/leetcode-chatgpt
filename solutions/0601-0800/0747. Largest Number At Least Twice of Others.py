from typing import List

class Solution:
    def dominantIndex(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 0
        
        max_num = max(nums)
        max_index = nums.index(max_num)
        
        for num in nums:
            if num != max_num and num * 2 > max_num:
                return -1
        
        return max_index
