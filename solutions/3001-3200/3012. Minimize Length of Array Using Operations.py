from typing import List


class Solution:
    def minimumArrayLength(self, nums: List[int]) -> int:
        smallest = min(nums)
        if any(x % smallest for x in nums):
            return 1
        return (nums.count(smallest) + 1) // 2
