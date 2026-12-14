from typing import List


class Solution:
    def numberOfSequence(self, n: int, sick: List[int]) -> int:
        mod = 1_000_000_007

        def factorial(size):
            result = 1
            for i in range(2, size + 1):
                result = result * i % mod
            return result

        denominator = factorial(sick[0]) * factorial(n - 1 - sick[-1]) % mod
        choices = 0
        for i in range(1, len(sick)):
            gap = sick[i] - sick[i - 1] - 1
            if gap:
                denominator = denominator * factorial(gap) % mod
                # Both ends are available until only one position is left.
                choices += gap - 1

        orders = factorial(n - len(sick)) * pow(denominator, -1, mod) % mod
        return orders * pow(2, choices, mod) % mod
