from functools import cache
from typing import List

class Solution:
    def ways(self, pizza: List[str], k: int) -> int:
        rows, cols = len(pizza), len(pizza[0])
        mod = 10**9 + 7
        apples = [[0] * (cols + 1) for _ in range(rows + 1)]
        for r in range(rows - 1, -1, -1):
            for c in range(cols - 1, -1, -1):
                apples[r][c] = (apples[r + 1][c] + apples[r][c + 1]
                                - apples[r + 1][c + 1] + (pizza[r][c] == 'A'))

        @cache
        def count(r, c, pieces):
            total = apples[r][c]
            if total < pieces:
                return 0
            if pieces == 1:
                return 1
            result = 0
            for cut in range(r + 1, rows):
                if apples[cut][c] < total:
                    result += count(cut, c, pieces - 1)
            for cut in range(c + 1, cols):
                if apples[r][cut] < total:
                    result += count(r, cut, pieces - 1)
            return result % mod

        return count(0, 0, k)
