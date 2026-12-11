class Solution:
    def reorderedPowerOf2(self, n: int) -> bool:
        digits = sorted(str(n))
        return any(digits == sorted(str(1 << exponent)) for exponent in range(31))
