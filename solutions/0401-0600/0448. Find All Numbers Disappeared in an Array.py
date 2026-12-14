from typing import List

class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        # mark the indices that correspond to the values in the array
        for i in range(len(nums)):
            index = abs(nums[i]) - 1
            nums[index] = -abs(nums[index])
        
        # collect the indices that were not marked
        result = []
        for i in range(len(nums)):
            if nums[i] > 0:
                result.append(i+1)
        
        return result
