from typing import List

class Solution:
    def findLengthOfLCIS(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        n = len(nums)
        longest_len = 1
        curr_len = 1
        
        for i in range(1, n):
            if nums[i] > nums[i-1]:
                curr_len += 1
            else:
                longest_len = max(longest_len, curr_len)
                curr_len = 1
                
        return max(longest_len, curr_len)
