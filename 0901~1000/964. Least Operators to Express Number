from functools import lru_cache


class Solution:
    def leastOpsExpressTarget(self, x: int, target: int) -> int:
        @lru_cache(None)
        def cost(value, power):
            unit = 2 if power == 0 else power
            if value == 0:
                return 0
            if value == 1:
                return unit
            quotient, remainder = divmod(value, x)
            positive = remainder * unit + cost(quotient, power + 1)
            if not remainder:
                return positive
            negative = (x - remainder) * unit + cost(quotient + 1, power + 1)
            return min(positive, negative)

        # Each term was charged for its sign; the first positive term has no sign.
        return cost(target, 0) - 1
