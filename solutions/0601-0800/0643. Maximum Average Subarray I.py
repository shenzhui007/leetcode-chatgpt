from typing import List

class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        # initialize variables
        curr_sum = sum(nums[:k])
        max_sum = curr_sum
        
        # iterate over the array and keep track of the maximum sum
        for i in range(k, len(nums)):
            curr_sum += nums[i] - nums[i-k]
            max_sum = max(max_sum, curr_sum)
        
        # calculate and return the maximum average
        return max_sum / k
