from collections import Counter
from typing import List

class Solution:
    def recoverArray(self, nums: List[int]) -> List[int]:
        nums.sort()
        first = nums[0]
        counts = Counter(nums)
        for value in counts:
            difference = value - first
            if difference == 0 or difference % 2:
                continue
            available = counts.copy()
            original = []
            for lower in nums:
                if available[lower] == 0:
                    continue
                upper = lower + difference
                if available[upper] == 0:
                    break
                available[lower] -= 1
                available[upper] -= 1
                original.append(lower + difference // 2)
            else:
                return original
