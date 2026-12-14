from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        from bisect import bisect_left
        ans = 0
        for i, x in enumerate(nums):
            j = bisect_left(PRIMES, x)
            if i%2:
                ans += 2 if x == 2 else int(PRIMES[j] == x)
            else:
                ans += PRIMES[j]-x
        return ans


def sieve():
    p = bytearray([1])*100004
    for i in range(2, 317):
        if p[i]:
            for j in range(i*i, len(p), i):
                p[j] = 0
    return [i for i in range(2, len(p)) if p[i]]


PRIMES = sieve()
