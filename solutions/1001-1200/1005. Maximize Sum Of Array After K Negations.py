from typing import List


class Solution:
    def largestSumAfterKNegations(self, nums: List[int], k: int) -> int:
        nums = sorted(nums)
        for i, value in enumerate(nums):
            if value >= 0 or k == 0:
                break
            nums[i] = -value
            k -= 1
        return sum(nums) - 2 * min(nums) * (k % 2)
