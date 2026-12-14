from typing import List
from collections import Counter

class Solution:
    def countMaxOrSubsets(self, nums: List[int]) -> int:
        counts = Counter({0:1})
        target = 0
        for x in nums:
            target |= x
            for y,count in list(counts.items()):
                counts[x|y] += count
        return counts[target]
