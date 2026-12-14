from math import inf
from typing import List


class Solution:
    def minimumSum(self, nums: List[int]) -> int:
        n = len(nums)
        suffix = nums.copy()
        for i in range(n - 2, -1, -1):
            suffix[i] = min(nums[i], suffix[i + 1])

        best = inf
        left = nums[0]
        for j in range(1, n - 1):
            right = suffix[j + 1]
            if left < nums[j] > right:
                best = min(best, left + nums[j] + right)
            left = min(left, nums[j])
        return -1 if best == inf else best
