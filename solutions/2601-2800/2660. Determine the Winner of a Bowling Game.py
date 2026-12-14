from typing import List


class Solution:
    def isWinner(self, player1: List[int], player2: List[int]) -> int:
        def score(turns):
            total = 0
            last_strike = -3
            for i, pins in enumerate(turns):
                total += pins * (2 if i - last_strike <= 2 else 1)
                if pins == 10:
                    last_strike = i
            return total

        first, second = score(player1), score(player2)
        if first == second:
            return 0
        return 1 if first > second else 2
