from functools import cache
from typing import List


class Solution:
    def findPermutation(self, nums: List[int]) -> List[int]:
        n = len(nums)

        @cache
        def cost(last, remaining):
            if not remaining:
                return abs(last - nums[0])
            return min(abs(last - nums[i]) + cost(i, remaining ^ (1 << i))
                       for i in range(1, n) if remaining & (1 << i))

        # Rotate the cycle to start at zero, then take the smallest optimal successor.
        path = [0]
        remaining = (1 << n) - 2
        while remaining:
            last = path[-1]
            target = cost(last, remaining)
            for i in range(1, n):
                bit = 1 << i
                if remaining & bit and abs(last - nums[i]) + cost(i, remaining ^ bit) == target:
                    path.append(i)
                    remaining ^= bit
                    break
        return path
