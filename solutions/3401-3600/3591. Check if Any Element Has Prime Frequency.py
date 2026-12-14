from typing import List


class Solution:
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
        from collections import Counter
        from math import isqrt
        return any(n > 1 and all(n%i for i in range(2, isqrt(n)+1))
                   for n in Counter(nums).values())
