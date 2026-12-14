from functools import cache


class Solution:
    def count(self, num1: str, num2: str, min_sum: int, max_sum: int) -> int:
        n = len(num2)
        lower = list(map(int, num1.zfill(n)))
        upper = list(map(int, num2))

        @cache
        def ways(i, total, tight_low, tight_high):
            if total > max_sum or total + 9 * (n - i) < min_sum:
                return 0
            if i == n:
                return 1
            low = lower[i] if tight_low else 0
            high = upper[i] if tight_high else 9
            count = 0
            for digit in range(low, high + 1):
                count += ways(i + 1, total + digit, tight_low and digit == low,
                              tight_high and digit == high)
            return count % 1_000_000_007

        return ways(0, 0, True, True)
