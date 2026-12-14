from typing import List

class Solution:
    def maximumTop(self, nums: List[int], k: int) -> int:
        length = len(nums)
        if length == 1:
            return -1 if k % 2 else nums[0]
        best = nums[k] if k < length else -1
        for i in range(min(length, k - 1)):
            best = max(best, nums[i])
        return best
