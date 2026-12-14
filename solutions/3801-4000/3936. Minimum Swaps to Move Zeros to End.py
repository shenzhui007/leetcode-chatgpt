from typing import List


class Solution:
    def minimumSwaps(self, nums: List[int]) -> int:
        return sum(nums[i] == 0 for i in range(len(nums)-nums.count(0)))
