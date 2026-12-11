from math import gcd
from typing import List

class Solution:
    def replaceNonCoprimes(self, nums: List[int]) -> List[int]:
        result = []
        for value in nums:
            while result:
                divisor = gcd(result[-1], value)
                if divisor == 1:
                    break
                value = value // divisor * result.pop()
            result.append(value)
        return result
