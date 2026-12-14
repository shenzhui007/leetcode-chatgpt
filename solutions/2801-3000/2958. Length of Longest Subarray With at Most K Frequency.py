from collections import defaultdict
from typing import List


class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        counts = defaultdict(int)
        left = best = 0
        for right, x in enumerate(nums):
            counts[x] += 1
            while counts[x] > k:
                counts[nums[left]] -= 1
                left += 1
            best = max(best, right - left + 1)
        return best
