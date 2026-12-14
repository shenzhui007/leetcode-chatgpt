from collections import Counter
from typing import List

class Solution:
    def destroyTargets(self, nums: List[int], space: int) -> int:
        counts = Counter(value % space for value in nums)
        largest = max(counts.values())
        return min(value for value in nums if counts[value % space] == largest)
