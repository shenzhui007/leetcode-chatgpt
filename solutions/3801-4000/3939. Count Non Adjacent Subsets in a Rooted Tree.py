from typing import List


class Solution:
    def countValidSubsets(self, parent: List[int], nums: List[int], k: int) -> int:
        mod = 1000000007
        base = 1 << 72
        wrap = base**k-1

        def merge(a, b):
            value = a*b%wrap
            result = 0
            for i in range(k):
                result |= ((value & (base-1))%mod) << (72*i)
                value >>= 72
            return result

        off = [1]*len(nums)
        on = [base**(x%k) for x in nums]
        for i in range(len(nums)-1, 0, -1):
            p = parent[i]
            on[p] = merge(on[p], off[i])
            off[p] = merge(off[p], off[i]+on[i])
        return (((on[0]+off[0]) & (base-1))-1)%mod
