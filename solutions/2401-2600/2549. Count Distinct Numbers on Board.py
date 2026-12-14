class Solution:
    def distinctIntegers(self, n: int) -> int:
        # Each x above 2 adds x-1. Modulo 1 can never give remainder 1.
        return max(1, n - 1)
