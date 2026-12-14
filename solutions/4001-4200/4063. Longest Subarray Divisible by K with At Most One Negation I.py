from typing import List


class Solution:
    def longestSubarray(self, nums: List[int], k: int) -> int:
        best = 0
        for i in range(len(nums)):
            shifts = {0}
            total = 0
            for j in range(i, len(nums)):
                total += nums[j]
                shifts.add(2 * nums[j] % k)
                if total % k in shifts:
                    best = max(best, j - i + 1)
        return best
