from typing import List

class Solution:
    def longestNiceSubarray(self, nums: List[int]) -> int:
        left = bits = best = 0
        for right, value in enumerate(nums):
            while bits & value:
                bits ^= nums[left]
                left += 1
            bits |= value
            best = max(best, right - left + 1)
        return best
