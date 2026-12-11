from functools import cache

class Solution:
    def minDays(self, n: int) -> int:
        @cache
        def days(remaining):
            if remaining <= 1:
                return remaining
            return 1 + min(remaining % 2 + days(remaining // 2),
                           remaining % 3 + days(remaining // 3))
        return days(n)
