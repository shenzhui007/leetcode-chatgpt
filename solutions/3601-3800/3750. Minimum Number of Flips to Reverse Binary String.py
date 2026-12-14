class Solution:
    def minimumFlips(self, n: int) -> int:
        s = bin(n)[2:]
        return sum(x != y for x, y in zip(s, s[::-1]))
