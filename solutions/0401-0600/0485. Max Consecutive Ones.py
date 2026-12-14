from typing import List

class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_count = 0  # to store the maximum count of consecutive 1s
        count = 0  # to store the current count of consecutive 1s
        
        for num in nums:
            if num == 1:
                count += 1
            else:
                max_count = max(max_count, count)
                count = 0
                
        return max(max_count, count)  # return the maximum count of consecutive 1s
