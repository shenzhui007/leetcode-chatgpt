from math import isqrt
from typing import List


class Solution:
    def primeSubOperation(self, nums: List[int]) -> bool:
        limit = max(nums)
        prime = [False, False] + [True] * (limit - 1)
        for p in range(2, isqrt(limit) + 1):
            if prime[p]:
                for multiple in range(p * p, limit + 1, p):
                    prime[multiple] = False

        largest = [0] * (limit + 1)
        for i in range(2, limit + 1):
            largest[i] = i if prime[i] else largest[i - 1]
        previous = 0
        for x in nums:
            if x <= previous:
                return False
            previous = x - largest[x - previous - 1]
        return True
