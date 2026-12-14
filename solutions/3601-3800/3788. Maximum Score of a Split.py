from typing import List


class Solution:
    def maximumScore(self, nums: List[int]) -> int:
        total = sum(nums)
        low = nums[-1]
        ans = float("-inf")
        for i in range(len(nums)-1, 0, -1):
            total -= nums[i]
            low = min(low, nums[i])
            ans = max(ans, total-low)
        return ans
