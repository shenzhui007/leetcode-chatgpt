from typing import List


class Solution:
    def gcdSum(self, nums: List[int]) -> int:
        from math import gcd
        high = 0
        a = []
        for x in nums:
            high = max(high, x)
            a.append(gcd(high, x))
        a.sort()
        return sum(gcd(a[i], a[-1-i]) for i in range(len(a)//2))
