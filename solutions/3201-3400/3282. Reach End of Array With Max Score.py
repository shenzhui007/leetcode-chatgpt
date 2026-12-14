from typing import List


class Solution:
    def findMaximumScore(self, nums: List[int]) -> int:
        best = total = 0
        for x in nums:
            total += best
            best = max(best, x)
        return total
