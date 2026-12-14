from typing import List


class Solution:
    def minimumOperations(self, nums: List[int], target: List[int]) -> int:
        last = total = 0
        for x, y in zip(nums, target):
            delta = y - x
            total += max(0, delta - last)
            last = delta
        return total + max(0, -last)
