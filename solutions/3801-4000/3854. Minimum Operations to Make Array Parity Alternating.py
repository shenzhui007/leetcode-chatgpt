from typing import List


class Solution:
    def makeParityAlternating(self, nums: List[int]) -> List[int]:
        if len(nums) == 1:
            return [0, 0]

        def solve(p):
            cost = 0
            low, high = float("inf"), float("-inf")
            for i, x in enumerate(nums):
                d = (i+x+p)%2
                cost += d
                low = min(low, x+d)
                high = max(high, x-d)
            return [cost, max(1, high-low)]

        return min(solve(0), solve(1))
