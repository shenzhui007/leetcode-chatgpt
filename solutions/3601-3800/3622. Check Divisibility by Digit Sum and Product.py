class Solution:
    def checkDivisibility(self, n: int) -> bool:
        from math import prod
        digits = list(map(int, str(n)))
        return n%(sum(digits)+prod(digits)) == 0
