class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        from functools import cache

        def solve(n):
            digits = list(map(int, str(n)))

            @cache
            def dp(i, a, b, tight):
                if i == len(digits):
                    return 1, 0
                limit = digits[i] if tight else 9
                count = total = 0
                for x in range(limit+1):
                    c = -1 if b == -1 and not x else x
                    ways, value = dp(i+1, b, c, tight and x == limit)
                    count += ways
                    total += value
                    if a >= 0 and (a < b > x or a > b < x):
                        total += ways
                return count, total

            return dp(0, -1, -1, True)[1]

        return solve(num2)-solve(num1-1)
