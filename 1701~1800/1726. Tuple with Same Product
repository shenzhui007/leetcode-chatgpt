from collections import defaultdict
from typing import List

class Solution:
    def tupleSameProduct(self, nums: List[int]) -> int:
        counts = defaultdict(int)
        total = 0
        for i, first in enumerate(nums):
            for j in range(i):
                product = first * nums[j]
                total += 8 * counts[product]
                counts[product] += 1
        return total
