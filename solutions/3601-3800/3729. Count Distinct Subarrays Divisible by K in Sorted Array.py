from typing import List


class Solution:
    def numGoodSubarrays(self, nums: List[int], k: int) -> int:
        from collections import Counter
        from math import gcd
        freq = Counter({0: 1})
        ans = rem = run = 0
        prev = None
        for x in nums:
            rem = (rem+x)%k
            run = run+1 if x == prev else 1
            prev = x
            ans += freq[rem]-(run-1)//(k//gcd(k, x))
            freq[rem] += 1
        return ans
