class Solution:
    def goodIntegers(self, l: int, r: int, k: int) -> int:
        from functools import cache

        def count(n):
            digits = str(n)

            @cache
            def dp(i, prev, tight):
                if i == len(digits):
                    return 1
                top = int(digits[i]) if tight else 9
                ans = 0
                for d in range(top+1):
                    if prev < 0 or abs(d-prev) <= k:
                        x = -1 if prev < 0 and d == 0 else d
                        ans += dp(i+1, x, tight and d == top)
                return ans

            return dp(0, -1, True)

        return count(r)-count(l-1)
