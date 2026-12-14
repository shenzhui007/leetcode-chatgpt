from typing import List

class Solution:
    def goodIndices(self, nums: List[int], k: int) -> List[int]:
        length = len(nums)
        decreasing = [1] * length
        increasing = [1] * length
        for i in range(1, length):
            if nums[i - 1] >= nums[i]:
                decreasing[i] = decreasing[i - 1] + 1
        for i in range(length - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                increasing[i] = increasing[i + 1] + 1
        return [i for i in range(k, length - k)
                if decreasing[i - 1] >= k and increasing[i + 1] >= k]
