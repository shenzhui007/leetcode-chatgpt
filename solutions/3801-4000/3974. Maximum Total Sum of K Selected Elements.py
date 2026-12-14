from typing import List


class Solution:
    def maxSum(self, nums: List[int], k: int, mul: int) -> int:
        return sum(x*max(1, mul-i) for i, x in enumerate(sorted(nums, reverse=True)[:k]))
