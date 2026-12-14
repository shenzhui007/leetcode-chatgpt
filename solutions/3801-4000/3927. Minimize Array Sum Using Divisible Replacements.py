from typing import List


class Solution:
    def minArraySum(self, nums: List[int]) -> int:
        limit = max(nums)+1
        best = [0]*limit
        for x in sorted(set(nums)):
            if not best[x]:
                for y in range(x, limit, x):
                    if not best[y]:
                        best[y] = x
        return sum(best[x] for x in nums)
