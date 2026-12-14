from typing import List


class Solution:
    def checkEqualPartitions(self, nums: List[int], target: int) -> bool:
        from math import prod
        from itertools import combinations
        return prod(nums) == target**2 and any(prod(group) == target
            for size in range(1, len(nums)//2+1) for group in combinations(nums, size))
