from math import isqrt
from typing import List


class Solution:
    def maximumPrimeDifference(self, nums: List[int]) -> int:
        primes = {x for x in range(2, 101) if all(x % d for d in range(2, isqrt(x) + 1))}
        first = next(i for i, x in enumerate(nums) if x in primes)
        last = next(i for i in range(len(nums) - 1, -1, -1) if nums[i] in primes)
        return last - first
