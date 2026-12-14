from typing import List


class Solution:
    def alternatingXOR(self, nums: List[int], target1: int, target2: int) -> int:
        from collections import Counter
        mod = 1000000007
        even, odd = Counter({0: 1}), Counter()
        x = 0
        for v in nums:
            x ^= v
            a, b = even[x ^ target1], odd[x ^ target2]
            odd[x] = (odd[x]+a)%mod
            even[x] = (even[x]+b)%mod
        return (a+b)%mod
