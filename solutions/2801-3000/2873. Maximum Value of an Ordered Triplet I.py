from typing import List


class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
        suffix = nums.copy()
        for i in range(len(nums) - 2, -1, -1):
            suffix[i] = max(suffix[i], suffix[i + 1])
        best = 0
        largest = nums[0]
        for j in range(1, len(nums) - 1):
            best = max(best, (largest - nums[j]) * suffix[j + 1])
            largest = max(largest, nums[j])
        return best
