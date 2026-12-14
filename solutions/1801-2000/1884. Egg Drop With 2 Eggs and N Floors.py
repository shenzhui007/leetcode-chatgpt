from math import isqrt

class Solution:
    def twoEggDrop(self, n: int) -> int:
        moves = (isqrt(1 + 8 * n) - 1) // 2
        return moves + (moves * (moves + 1) // 2 < n)
