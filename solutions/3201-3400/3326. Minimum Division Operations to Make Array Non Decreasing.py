from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        from math import isqrt
        from functools import cache

        @cache
        def factor(x):
            for d in range(2, isqrt(x) + 1):
                if x % d == 0:
                    return d
            return x

        limit = nums[-1]
        steps = 0
        for x in reversed(nums[:-1]):
            if x > limit:
                x = factor(x)
                if x > limit:
                    return -1
                steps += 1
            limit = x
        return steps
