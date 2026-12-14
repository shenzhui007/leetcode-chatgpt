from functools import cache
from typing import List

class Solution:
    def earliestAndLatest(self, n: int, firstPlayer: int, secondPlayer: int) -> List[int]:
        @cache
        def rounds(size, a, b):
            if a + b == size + 1:
                return 1, 1
            states = {(0, 0)}
            for left in range(1, (size + 1) // 2 + 1):
                right = size + 1 - left
                if left in (a, b):
                    candidates = (left,)
                elif right in (a, b):
                    candidates = (right,)
                else:
                    candidates = (left, right)
                states = {(x + (winner < a), y + (winner < b))
                          for x, y in states for winner in candidates}
            earliest = size
            latest = 0
            for x, y in states:
                low, high = rounds((size + 1) // 2, x + 1, y + 1)
                earliest = min(earliest, low + 1)
                latest = max(latest, high + 1)
            return earliest, latest

        return list(rounds(n, firstPlayer, secondPlayer))
