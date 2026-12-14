from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        flips = 0
        for i in range(len(nums) - 2):
            if not nums[i]:
                flips += 1
                nums[i + 1] ^= 1
                nums[i + 2] ^= 1
        return flips if all(nums[-2:]) else -1
