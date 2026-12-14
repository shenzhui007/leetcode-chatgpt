class Solution:
    def completePrime(self, num: int) -> bool:
        from math import isqrt

        def prime(x):
            return x > 1 and all(x%i for i in range(2, isqrt(x)+1))

        s = str(num)
        return all(prime(int(s[:i])) and prime(int(s[-i:])) for i in range(1, len(s)+1))
