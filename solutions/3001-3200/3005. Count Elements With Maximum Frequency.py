from collections import Counter
from typing import List


class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        counts = Counter(nums).values()
        highest = max(counts)
        return sum(c for c in counts if c == highest)
