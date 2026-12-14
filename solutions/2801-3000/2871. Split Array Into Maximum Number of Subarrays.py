from typing import List


class Solution:
    def maxSubarrays(self, nums: List[int]) -> int:
        parts = 0
        current = -1
        for x in nums:
            current &= x
            if current == 0:
                parts += 1
                current = -1
        return max(parts, 1)
