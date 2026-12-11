from typing import List

class Solution:
    def distinctPrimeFactors(self, nums: List[int]) -> int:
        primes = set()
        for value in set(nums):
            factor = 2
            while factor * factor <= value:
                if value % factor == 0:
                    primes.add(factor)
                    while value % factor == 0:
                        value //= factor
                factor += 1
            if value > 1:
                primes.add(value)
        return len(primes)
