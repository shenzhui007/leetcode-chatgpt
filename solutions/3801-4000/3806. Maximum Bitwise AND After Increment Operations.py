from typing import List


class Solution:
    def maximumAND(self, nums: List[int], k: int, m: int) -> int:
        ans = 0
        for j in reversed(range((max(nums)+k).bit_length())):
            mask = ans | (1 << j)
            costs = []
            for x in nums:
                width = (mask & ~x).bit_length()
                costs.append((mask-x) & ((1 << width)-1))
            costs.sort()
            if sum(costs[:m]) <= k:
                ans = mask
        return ans
