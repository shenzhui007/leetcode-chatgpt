from collections import defaultdict
from typing import List

class Solution:
    def countNicePairs(self, nums: List[int]) -> int:
        counts = defaultdict(int)
        total = 0
        for value in nums:
            key = value - int(str(value)[::-1])
            total += counts[key]
            counts[key] += 1
        return total % (10**9 + 7)
