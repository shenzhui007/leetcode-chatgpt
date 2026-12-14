from collections import Counter
from typing import List


class Solution:
    def squareFreeSubsets(self, nums: List[int]) -> int:
        mod = 1_000_000_007
        primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)
        counts = Counter(nums)
        ways = [0] * (1 << len(primes))
        ways[0] = pow(2, counts.pop(1, 0), mod)
        for x, count in counts.items():
            if any(x % (p * p) == 0 for p in primes):
                continue
            mask = sum(1 << i for i, p in enumerate(primes) if x % p == 0)
            # At most one copy of x can occur. Updated masks overlap x.
            for used, size in enumerate(ways):
                if size and not used & mask:
                    target = used | mask
                    ways[target] = (ways[target] + count * size) % mod
        return (sum(ways) - 1) % mod
