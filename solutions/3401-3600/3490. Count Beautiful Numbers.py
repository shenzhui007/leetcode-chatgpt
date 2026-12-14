class Solution:
    def beautifulNumbers(self, l: int, r: int) -> int:
        from functools import cache

        def count(n):
            digits = list(map(int, str(n)))

            @cache
            def solve(i, total, product, tight):
                if i == len(digits):
                    return int(total > 0 and product % total == 0)
                limit = digits[i] if tight else 9
                return sum(solve(i+1, total+d, product*d if total or d else 1,
                                 tight and d == limit) for d in range(limit+1))

            return solve(0, 0, 1, True)

        return count(r) - count(l-1)
