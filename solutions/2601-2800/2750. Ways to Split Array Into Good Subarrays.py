from typing import List


class Solution:
    def numberOfGoodSubarraySplits(self, nums: List[int]) -> int:
        previous = -1
        ways = 1
        for i, bit in enumerate(nums):
            if bit:
                if previous != -1:
                    ways = ways * (i - previous) % (10**9 + 7)
                previous = i
        return ways if previous != -1 else 0
