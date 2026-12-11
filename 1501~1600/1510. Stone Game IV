from math import isqrt

class Solution:
    def winnerSquareGame(self, n: int) -> bool:
        squares = [i * i for i in range(1, isqrt(n) + 1)]
        winning = [False] * (n + 1)
        for stones in range(1, n + 1):
            for take in squares:
                if take > stones:
                    break
                if not winning[stones - take]:
                    winning[stones] = True
                    break
        return winning[n]
