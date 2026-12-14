class Solution:
    def countNoZeroPairs(self, n: int) -> int:
        from functools import cache

        @cache
        def count(t, a, b):
            if not t:
                return 1
            if not a and not b:
                return 0
            ans = 0
            for x in range(10 if a else 1):
                y = (t-x)%10
                if x+y <= t and (b or not y):
                    ans += count((t-x-y)//10, x > 0, y > 0)
            return ans

        return sum(count((n-x-y)//10, True, True)
                   for x in range(1, 10) for y in range(1, 10)
                   if x+y <= n and (n-x-y)%10 == 0)
