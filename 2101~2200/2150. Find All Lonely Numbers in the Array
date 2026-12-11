from collections import Counter
from typing import List

class Solution:
    def findLonely(self, nums: List[int]) -> List[int]:
        counts = Counter(nums)
        return [value for value, count in counts.items()
                if count == 1 and value - 1 not in counts and value + 1 not in counts]
