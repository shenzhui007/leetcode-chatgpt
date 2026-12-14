from typing import List


class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        difference = k
        for x in nums:
            difference ^= x
        return difference.bit_count()
