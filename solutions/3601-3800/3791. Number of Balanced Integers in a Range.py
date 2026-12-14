class Solution:
    def countBalanced(self, low: int, high: int) -> int:
        from functools import cache

        def solve(n):
            s = str(n)

            @cache
            def dp(i, diff, tight):
                if i == len(s):
                    return int(diff == 0)
                limit = int(s[i]) if tight else 9
                return sum(dp(i+1, x-diff, tight and x == limit) for x in range(limit+1))

            return dp(0, 0, True)-1

        return solve(high)-solve(low-1)
