from typing import List

class Solution:
    def maxValueOfCoins(self, piles: List[List[int]], k: int) -> int:
        best = [0] * (k + 1)
        for pile in piles:
            prefix = [0]
            for i in range(min(k, len(pile))):
                prefix.append(prefix[-1] + pile[i])

            for limit in range(k, 0, -1):
                for take in range(1, min(limit, len(prefix) - 1) + 1):
                    best[limit] = max(best[limit], best[limit - take] + prefix[take])
        return best[k]
