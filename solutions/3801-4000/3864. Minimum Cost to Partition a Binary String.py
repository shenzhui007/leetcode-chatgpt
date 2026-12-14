class Solution:
    def minCost(self, s: str, encCost: int, flatCost: int) -> int:
        from itertools import accumulate
        pref = list(accumulate(map(int, s), initial=0))

        def cost(i, n):
            ones = pref[i+n]-pref[i]
            if not ones:
                return flatCost
            base = n*ones*encCost
            h = n//2
            return base if n%2 else min(base, cost(i, h)+cost(i+h, h))

        return cost(0, len(s))
