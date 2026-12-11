from typing import List


class Solution:
    def partitionDisjoint(self, nums: List[int]) -> int:
        left_max = overall_max = nums[0]
        boundary = 0
        for i in range(1, len(nums)):
            overall_max = max(overall_max, nums[i])
            if nums[i] < left_max:
                boundary = i
                left_max = overall_max
        return boundary + 1
