from typing import List


class Solution:
    def sumOfGoodSubsequences(self, nums: List[int]) -> int:
        from collections import Counter
        mod = 1000000007
        counts, sums = Counter(), Counter()
        for x in nums:
            c = 1 + counts[x-1] + counts[x+1]
            counts[x] = (counts[x] + c) % mod
            sums[x] = (sums[x] + sums[x-1] + sums[x+1] + x*c) % mod
        return sum(sums.values()) % mod
