from typing import List


class Solution:
    def minCost(self, nums: List[int], x: int) -> int:
        n = len(nums)
        cheapest = nums.copy()
        best = sum(nums)
        for turns in range(1, n):
            for i in range(n):
                # Python's negative indices wrap to the previous positions.
                cheapest[i] = min(cheapest[i], nums[i - turns])
            best = min(best, turns * x + sum(cheapest))
        return best
