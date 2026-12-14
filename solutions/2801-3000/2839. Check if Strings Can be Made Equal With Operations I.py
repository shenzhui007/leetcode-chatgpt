class Solution:
    def canBeEqual(self, s1: str, s2: str) -> bool:
        a, b, c, d = s1
        # The two independent swaps are (0, 2) and (1, 3).
        return s2 in (s1, c + b + a + d, a + d + c + b, c + d + a + b)
