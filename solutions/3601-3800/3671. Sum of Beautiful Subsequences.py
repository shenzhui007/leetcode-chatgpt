from typing import List


class Solution:
    def totalBeauty(self, nums: List[int]) -> int:
        from math import isqrt
        mod = 1000000007
        m = max(nums)
        phi = list(range(m+1))
        for p in range(2, m+1):
            if phi[p] == p:
                for j in range(p, m+1, p):
                    phi[j] -= phi[j]//p
        trees = {}
        ans = 0
        for x in nums:
            for f in range(1, isqrt(x)+1):
                if x%f:
                    continue
                for d in {f, x//f}:
                    if d not in trees:
                        trees[d] = [0]*(m//d+1)
                    a = trees[d]
                    i = x//d-1
                    ways = 1
                    while i:
                        ways += a[i]
                        i &= i-1
                    ways %= mod
                    ans += phi[d]*ways
                    i = x//d
                    while i < len(a):
                        a[i] = (a[i]+ways)%mod
                        i += i & -i
        return ans%mod
