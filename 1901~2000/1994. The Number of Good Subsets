from typing import List
from collections import Counter

class Solution:
    def numberOfGoodSubsets(self, nums: List[int]) -> int:
        mod = 10**9+7
        primes = (2,3,5,7,11,13,17,19,23,29)
        counts = Counter(nums)
        dp = [0]*1024
        dp[0] = 1
        for value in range(2,31):
            if not counts[value] or any(value%(p*p) == 0 for p in primes):
                continue
            mask = sum(1<<i for i,p in enumerate(primes) if value%p == 0)
            for used in range(1024):
                if not used & mask:
                    dp[used|mask] = (dp[used|mask]+dp[used]*counts[value])%mod
        return sum(dp[1:])*pow(2,counts[1],mod)%mod
