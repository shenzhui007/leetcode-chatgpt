from typing import List


class Solution:
    def isGood(self, nums: List[int]) -> bool:
        n = len(nums) - 1
        return max(nums) == n and nums.count(n) == 2 and len(set(nums)) == n
