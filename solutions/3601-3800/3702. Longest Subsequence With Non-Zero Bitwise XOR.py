from typing import List


class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        x = 0
        for v in nums:
            x ^= v
        return len(nums)-(x == 0) if any(nums) else 0
