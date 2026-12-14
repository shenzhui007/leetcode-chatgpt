class Solution:
    def reverseDegree(self, s: str) -> int:
        return sum(i*(123-ord(c)) for i, c in enumerate(s, 1))
