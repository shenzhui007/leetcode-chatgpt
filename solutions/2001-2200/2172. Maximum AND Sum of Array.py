from functools import lru_cache
from typing import List

class Solution:
    def maximumANDSum(self, nums: List[int], numSlots: int) -> int:
        powers = [3**i for i in range(numSlots)]

        @lru_cache(None)
        def assign(index, occupancy):
            if index == len(nums):
                return 0
            best = 0
            for slot, factor in enumerate(powers, 1):
                if occupancy // factor % 3 < 2:
                    score = (slot & nums[index]) + assign(index + 1, occupancy + factor)
                    best = max(best, score)
            return best

        return assign(0, 0)
