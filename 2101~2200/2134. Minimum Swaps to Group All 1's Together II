from typing import List

class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        ones = sum(nums)
        if not ones:
            return 0
        length = len(nums)
        in_window = sum(nums[i] for i in range(ones))
        best = in_window
        for start in range(1, length):
            in_window += nums[(start + ones - 1) % length] - nums[start - 1]
            best = max(best, in_window)
        return ones - best
