from typing import List


class Solution:
    def countSuffix(self, nums: List[int], target: List[int]) -> int:
        from collections import Counter
        if Counter(nums) != Counter(target):
            return 0
        low, high = 0, len(nums) - 1
        for i, x in enumerate(target):
            if i and target[i - 1] < x:
                low = i
            if nums[i] != x:
                high = min(high, i)
        return max(0, high - low + 1)
