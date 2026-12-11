from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        maximum = max(nums)
        best = run = 0
        for value in nums:
            run = run + 1 if value == maximum else 0
            best = max(best, run)
        return best
