class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        from math import prod
        while prod(map(int, str(n))) % t:
            n += 1
        return n
