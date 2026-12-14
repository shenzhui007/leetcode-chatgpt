from functools import lru_cache


class Solution:
    def countSteppingNumbers(self, low: str, high: str) -> int:
        low = low.zfill(len(high))

        @lru_cache(None)
        def count(i, previous, tight_low, tight_high):
            if i == len(high):
                return int(previous != -1)

            lower = int(low[i]) if tight_low else 0
            upper = int(high[i]) if tight_high else 9
            total = 0
            for digit in range(lower, upper + 1):
                if previous != -1 and abs(digit - previous) != 1:
                    continue
                # Padding zeros precede the first significant digit.
                last = -1 if previous == -1 and digit == 0 else digit
                total += count(i + 1, last, tight_low and digit == lower,
                               tight_high and digit == upper)
            return total % (10**9 + 7)

        return count(0, -1, True, True)
