from functools import lru_cache


class Solution:
    def minimumOperationsToMakeEqual(self, x: int, y: int) -> int:
        @lru_cache(None)
        def steps(value):
            if value <= y:
                return y - value
            best = value - y
            for d in (5, 11):
                # Reach the nearest multiple on either side before dividing.
                q, r = divmod(value, d)
                if q:
                    best = min(best, r + 1 + steps(q))
                if r:
                    best = min(best, d - r + 1 + steps(q + 1))
            return best

        return steps(x)
