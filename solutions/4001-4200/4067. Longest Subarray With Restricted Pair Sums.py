from typing import List


class Solution:
    def maxSubarray(self, nums: List[int]) -> int:
        last = {}
        left = best = 0
        for i, x in enumerate(nums):
            for j in range(left, i):
                y = nums[j]
                for z in (x + y, abs(x - y)):
                    if last.get(z, -1) > j:
                        left = j + 1
            last[x] = i
            best = max(best, i - left + 1)
        return best
