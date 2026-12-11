from functools import cache
from typing import List

class Solution:
    def minimumXORSum(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)

        @cache
        def assign(mask):
            i = mask.bit_count()
            if i == n:
                return 0
            return min((nums1[i] ^ nums2[j]) + assign(mask | (1 << j))
                       for j in range(n) if not mask >> j & 1)

        return assign(0)
