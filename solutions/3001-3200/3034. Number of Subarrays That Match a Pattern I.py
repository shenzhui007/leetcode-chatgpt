from typing import List


class Solution:
    def countMatchingSubarrays(self, nums: List[int], pattern: List[int]) -> int:
        signs = [(b > a) - (b < a) for a, b in zip(nums, nums[1:])]
        m = len(pattern)
        return sum(signs[i:i + m] == pattern for i in range(len(nums) - m))
