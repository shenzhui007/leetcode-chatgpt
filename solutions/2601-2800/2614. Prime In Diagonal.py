from math import isqrt
from typing import List


class Solution:
    def diagonalPrime(self, nums: List[List[int]]) -> int:
        best = 0
        for i, row in enumerate(nums):
            for x in (row[i], row[-1 - i]):
                if x > best and x > 1 and all(x % p for p in range(2, isqrt(x) + 1)):
                    best = x
        return best
