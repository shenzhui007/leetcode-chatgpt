from typing import List


class Solution:
    def magicalSum(self, m: int, k: int, nums: List[int]) -> int:
        from functools import cache
        from math import comb
        mod = 1000000007

        @cache
        def solve(i, left, carry, ones):
            if not left:
                return int(carry.bit_count() == ones)
            if i == len(nums) or ones <= 0 or carry.bit_count()+left < ones:
                return 0
            total = 0
            power = 1
            for take in range(left+1):
                x = carry+take
                total += comb(left, take)*power*solve(i+1, left-take, x//2, ones-x%2)
                power = power*nums[i] % mod
            return total % mod

        return solve(0, m, 0, k)
