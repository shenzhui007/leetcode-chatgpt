from typing import List

class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
        digits = sum(int(char) for value in nums for char in str(value))
        return sum(nums) - digits
