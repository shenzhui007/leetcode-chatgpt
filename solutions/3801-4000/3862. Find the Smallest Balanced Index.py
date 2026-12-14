from typing import List


class Solution:
    def smallestBalancedIndex(self, nums: List[int]) -> int:
        left, right = sum(nums), 1
        for i in reversed(range(len(nums))):
            left -= nums[i]
            if left == right:
                return i
            if left < right:
                break
            right *= nums[i]
        return -1
