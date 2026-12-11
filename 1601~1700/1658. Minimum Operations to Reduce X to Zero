from typing import List

class Solution:
    def minOperations(self, nums: List[int], x: int) -> int:
        target = sum(nums) - x
        if target < 0:
            return -1
        left = total = 0
        longest = -1
        for right, value in enumerate(nums):
            total += value
            while total > target:
                total -= nums[left]
                left += 1
            if total == target:
                longest = max(longest, right - left + 1)
        return len(nums) - longest if longest >= 0 else -1
