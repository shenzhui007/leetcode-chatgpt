from typing import List


class Solution:
    def longestGoodSubsequence(self, nums: List[int]) -> int:
        from math import isqrt
        limit = max(1, max(nums) - min(nums))
        prime = bytearray([1]) * (limit + 1)
        prime[0] = prime[1] = 0
        for p in range(2, isqrt(limit) + 1):
            if prime[p]:
                prime[p * p::p] = bytes((limit - p * p) // p + 1)
        zanurevilo = nums
        dp = [1] * len(nums)
        for i, x in enumerate(zanurevilo):
            for j in range(i):
                if dp[j] >= dp[i] and prime[abs(x - nums[j])]:
                    dp[i] = dp[j] + 1
        return max(dp)
