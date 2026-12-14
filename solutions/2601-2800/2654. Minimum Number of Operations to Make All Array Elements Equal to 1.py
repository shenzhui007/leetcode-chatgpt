from math import gcd
from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        ones = nums.count(1)
        if ones:
            return n - ones

        # A segment of length L and gcd 1 creates its first 1 in L - 1 steps.
        best = n + 1
        for left in range(n):
            common = nums[left]
            for right in range(left + 1, n):
                common = gcd(common, nums[right])
                if common == 1:
                    best = min(best, right - left + 1)
                    break
        return -1 if best > n else (best - 1) + (n - 1)
