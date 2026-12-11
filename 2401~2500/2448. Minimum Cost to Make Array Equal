from typing import List

class Solution:
    def minCost(self, nums: List[int], cost: List[int]) -> int:
        remaining = (sum(cost) + 1) // 2
        for median, weight in sorted(zip(nums, cost)):
            remaining -= weight
            if remaining <= 0:
                break
        return sum(weight * abs(value - median) for value, weight in zip(nums, cost))
