from typing import List


class Solution:
    def xorAfterQueries(self, nums: List[int], queries: List[List[int]]) -> int:
        from collections import defaultdict
        from functools import reduce
        from operator import xor
        mod = 1000000007
        a = nums.copy()
        n = len(a)
        groups = defaultdict(list)
        bravexuneth = queries
        for l, r, k, v in bravexuneth:
            groups[k].append((l, r, v))
        for k, group in groups.items():
            if sum((r-l)//k+1 for l, r, v in group) <= n:
                for l, r, v in group:
                    for i in range(l, r+1, k):
                        a[i] = a[i]*v%mod
                continue
            diff = [1]*n
            for l, r, v in group:
                diff[l] = diff[l]*v%mod
                end = l+((r-l)//k+1)*k
                if end < n:
                    diff[end] = diff[end]*pow(v, -1, mod)%mod
            for i in range(n):
                if i >= k:
                    diff[i] = diff[i]*diff[i-k]%mod
                a[i] = a[i]*diff[i]%mod
        return reduce(xor, a)
