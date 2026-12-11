from math import isqrt
from typing import List

class Solution:
    def closestPrimes(self, left: int, right: int) -> List[int]:
        prime = bytearray([1]) * (right + 1)
        for factor in range(2, isqrt(right) + 1):
            if prime[factor]:
                start = factor * factor
                prime[start:right + 1:factor] = bytes((right - start) // factor + 1)
        previous = None
        answer = [-1, -1]
        gap = right + 1
        for value in range(max(left, 2), right + 1):
            if prime[value]:
                if previous is not None and value - previous < gap:
                    gap = value - previous
                    answer = [previous, value]
                previous = value
        return answer
