from typing import List


class Solution:
    def shiftDistance(self, s: str, t: str, nextCost: List[int], previousCost: List[int]) -> int:
        def cost(a, b, step, prices):
            total = 0
            while a != b:
                total += prices[a]
                a = (a + step) % 26
            return total

        ans = 0
        for x, y in zip(s, t):
            a, b = ord(x)-97, ord(y)-97
            ans += min(cost(a, b, 1, nextCost), cost(a, b, -1, previousCost))
        return ans
