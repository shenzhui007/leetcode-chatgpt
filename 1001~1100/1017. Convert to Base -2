class Solution:
    def baseNeg2(self, n: int) -> str:
        if n == 0:
            return "0"
        bits = []
        while n:
            bit = n & 1
            bits.append(str(bit))
            n = (n - bit) // -2
        return "".join(reversed(bits))
