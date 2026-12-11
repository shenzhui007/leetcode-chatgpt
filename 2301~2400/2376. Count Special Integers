from functools import lru_cache

class Solution:
    def countSpecialNumbers(self, n: int) -> int:
        digits = list(map(int, str(n)))

        @lru_cache(None)
        def count(i, used, tight):
            if i == len(digits):
                return int(used != 0)
            upper = digits[i] if tight else 9
            total = 0
            for digit in range(upper + 1):
                limited = tight and digit == upper
                if used == 0 and digit == 0:
                    total += count(i + 1, 0, limited)
                else:
                    bit = 1 << digit
                    if not used & bit:
                        total += count(i + 1, used | bit, limited)
            return total

        return count(0, 0, True)
