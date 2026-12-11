from functools import lru_cache


class Solution:
    def soupServings(self, n: int) -> float:
        # Above this cutoff the remaining error from 1 is below 1e-5.
        if n >= 5000:
            return 1.0

        units = (n + 24) // 25

        @lru_cache(None)
        def probability(a, b):
            if a <= 0 and b <= 0:
                return 0.5
            if a <= 0:
                return 1.0
            if b <= 0:
                return 0.0
            return 0.25 * (
                probability(a - 4, b)
                + probability(a - 3, b - 1)
                + probability(a - 2, b - 2)
                + probability(a - 1, b - 3)
            )

        return probability(units, units)
