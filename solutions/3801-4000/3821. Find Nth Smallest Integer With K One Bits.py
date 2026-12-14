class Solution:
    def nthSmallest(self, n: int, k: int) -> int:
        from math import comb
        ans = 0
        for i in reversed(range(50)):
            skip = comb(i, k)
            if n > skip:
                n -= skip
                ans |= 1 << i
                k -= 1
        return ans
