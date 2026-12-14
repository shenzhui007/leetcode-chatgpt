from collections import Counter
from typing import List


class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], k: int) -> int:
        limit = max(nums1) // k
        freq = [0] * (limit + 1)
        for x in nums1:
            if x % k == 0:
                freq[x // k] += 1

        total = 0
        for divisor, count in Counter(nums2).items():
            for multiple in range(divisor, limit + 1, divisor):
                total += count * freq[multiple]
        return total
