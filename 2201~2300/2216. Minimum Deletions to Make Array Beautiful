from typing import List

class Solution:
    def minDeletion(self, nums: List[int]) -> int:
        retained = 0
        first = None
        for value in nums:
            if retained % 2 == 0:
                first = value
                retained += 1
            elif value != first:
                retained += 1
        return len(nums) - retained + retained % 2
