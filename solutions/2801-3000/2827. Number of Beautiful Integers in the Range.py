from functools import lru_cache


class Solution:
    def numberOfBeautifulIntegers(self, low: int, high: int, k: int) -> int:
        def count(bound):
            digits = str(bound)

            @lru_cache(None)
            def visit(i, balance, remainder, started, tight):
                if abs(balance) > len(digits) - i:
                    return 0
                if i == len(digits):
                    return int(started and balance == 0 and remainder == 0)
                upper = int(digits[i]) if tight else 9
                total = 0
                for d in range(upper + 1):
                    active = started or d != 0
                    change = (1 if d % 2 else -1) if active else 0
                    total += visit(i + 1, balance + change, (10 * remainder + d) % k,
                                   active, tight and d == upper)
                return total

            return visit(0, 0, 0, False, True)

        return count(high) - count(low - 1)
