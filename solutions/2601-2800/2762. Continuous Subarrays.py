from typing import List


class Solution:
    def continuousSubarrays(self, nums: List[int]) -> int:
        counts = {}
        left = total = 0
        for right, x in enumerate(nums):
            counts[x] = counts.get(x, 0) + 1
            # A valid window contains at most three distinct integers.
            while max(counts) - min(counts) > 2:
                y = nums[left]
                counts[y] -= 1
                if counts[y] == 0:
                    del counts[y]
                left += 1
            total += right - left + 1
        return total
