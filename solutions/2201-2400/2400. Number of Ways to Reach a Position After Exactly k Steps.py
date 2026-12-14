from math import comb

class Solution:
    def numberOfWays(self, startPos: int, endPos: int, k: int) -> int:
        displacement = abs(endPos - startPos)
        if displacement > k or (k - displacement) % 2:
            return 0
        return comb(k, (k - displacement) // 2) % (10**9 + 7)
