from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        from itertools import pairwise
        return sum(max(0, x-y) for x, y in pairwise(nums))
