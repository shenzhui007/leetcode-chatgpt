from collections import defaultdict
from typing import List

class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        seen = defaultdict(int)
        pairs = 0
        for value in nums:
            pairs += seen[value]
            seen[value] += 1
        return pairs
