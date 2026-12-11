from math import gcd, isqrt

class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        common = gcd(a, b)
        count = 0
        for divisor in range(1, isqrt(common) + 1):
            if common % divisor == 0:
                count += 1 if divisor * divisor == common else 2
        return count
