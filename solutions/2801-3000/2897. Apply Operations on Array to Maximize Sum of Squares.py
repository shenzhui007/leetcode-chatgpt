from typing import List


class Solution:
    def maxSum(self, nums: List[int], k: int) -> int:
        packed = [0] * k
        for bit in range(max(nums).bit_length()):
            mask = 1 << bit
            copies = sum(1 for x in nums if x & mask)
            for i in range(min(copies, k)):
                packed[i] |= mask
        return sum(x * x for x in packed) % 1_000_000_007
