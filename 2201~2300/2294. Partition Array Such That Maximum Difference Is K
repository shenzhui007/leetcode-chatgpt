from typing import List

class Solution:
    def partitionArray(self, nums: List[int], k: int) -> int:
        minimum = None
        groups = 0
        for value in sorted(nums):
            if minimum is None or value - minimum > k:
                minimum = value
                groups += 1
        return groups
