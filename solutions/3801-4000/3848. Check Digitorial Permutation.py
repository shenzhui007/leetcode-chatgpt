class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:
        from math import factorial
        s = str(n)
        return sorted(s) == sorted(str(sum(factorial(int(c)) for c in s)))
