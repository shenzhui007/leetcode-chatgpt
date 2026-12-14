from heapq import nlargest, nsmallest
from typing import List


class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        low = nsmallest(3, nums)
        high = nlargest(3, nums)
        # Replace two extremes by copies of retained elements.
        return min(high[2 - i] - low[i] for i in range(3))
