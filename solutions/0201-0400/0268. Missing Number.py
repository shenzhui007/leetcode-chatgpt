from typing import List

class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        total_sum = (n * (n + 1)) // 2 # formula to find sum of first n natural numbers
        array_sum = sum(nums)
        return total_sum - array_sum
