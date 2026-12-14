class Solution:
    def countGoodIntegersOnPath(self, l: int, r: int, directions: str) -> int:
        from functools import cache
        from itertools import accumulate
        path = set(accumulate((4 if d == "D" else 1 for d in directions), initial=0))

        def count(n):
            if n < 0:
                return 0
            digits = str(n).zfill(16)

            @cache
            def dp(i, last, tight):
                if i == 16:
                    return 1
                top = int(digits[i]) if tight else 9
                lo = last if i in path else 0
                return sum(dp(i+1, x if i in path else last, tight and x == top) for x in range(lo, top+1))

            return dp(0, 0, True)

        return count(r)-count(l-1)
