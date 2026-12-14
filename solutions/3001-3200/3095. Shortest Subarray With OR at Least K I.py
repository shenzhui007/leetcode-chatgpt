from typing import List


class Solution:
    def minimumSubarrayLength(self, nums: List[int], k: int) -> int:
        best = len(nums) + 1
        for i in range(len(nums)):
            value = 0
            for j in range(i, len(nums)):
                value |= nums[j]
                if value >= k:
                    best = min(best, j - i + 1)
                    break
        return best if best <= len(nums) else -1
