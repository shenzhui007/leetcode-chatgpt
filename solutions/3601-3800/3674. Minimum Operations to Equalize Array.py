from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        return int(min(nums) != max(nums))
