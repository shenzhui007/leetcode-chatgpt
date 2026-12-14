from collections import Counter
from typing import List


class Solution:
    def countCompleteSubarrays(self, nums: List[int]) -> int:
        required = len(set(nums))
        counts = Counter()
        left = total = 0
        for value in nums:
            counts[value] += 1
            while len(counts) == required:
                old = nums[left]
                counts[old] -= 1
                if counts[old] == 0:
                    del counts[old]
                left += 1
            # Every start before left gives a complete subarray ending here.
            total += left
        return total
