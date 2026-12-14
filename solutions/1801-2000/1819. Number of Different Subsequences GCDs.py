from math import gcd
from typing import List

class Solution:
    def countDifferentSubsequenceGCDs(self, nums: List[int]) -> int:
        present = set(nums)
        maximum = max(nums)
        total = 0
        for candidate in range(1, maximum + 1):
            value = 0
            for multiple in range(candidate, maximum + 1, candidate):
                if multiple in present:
                    value = gcd(value, multiple)
                    if value == candidate:
                        total += 1
                        break
        return total
