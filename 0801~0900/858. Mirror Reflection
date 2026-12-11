from math import gcd


class Solution:
    def mirrorReflection(self, p: int, q: int) -> int:
        common = gcd(p, q)
        p //= common
        q //= common
        if p % 2 == 0:
            return 2
        return 1 if q % 2 else 0
