from typing import List


class Solution:
    def findTheArrayConcVal(self, nums: List[int]) -> int:
        middle = len(nums) // 2
        total = nums[middle] if len(nums) % 2 else 0
        for i in range(middle):
            total += int(str(nums[i]) + str(nums[-1 - i]))
        return total
