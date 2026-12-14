from typing import List


class Solution:
    def subsequencePairCount(self, nums: List[int]) -> int:
        from math import gcd
        mod = 1000000007
        dp = {(0, 0): 1}
        for x in nums:
            nxt = dp.copy()
            for (a, b), count in dp.items():
                for key in ((gcd(a, x), b), (a, gcd(b, x))):
                    nxt[key] = (nxt.get(key, 0) + count) % mod
            dp = nxt
        return sum(v for (a, b), v in dp.items() if a == b and a) % mod
