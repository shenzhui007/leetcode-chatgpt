class Solution:
    def sumOfPrimesInRange(self, n: int) -> int:
        from math import isqrt
        a, b = sorted((n, int(str(n)[::-1])))
        return sum(x for x in range(max(2, a), b+1) if all(x%d for d in range(2, isqrt(x)+1)))
