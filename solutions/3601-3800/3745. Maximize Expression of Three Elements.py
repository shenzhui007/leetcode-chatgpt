from typing import List


class Solution:
    def maximizeExpressionOfThree(self, nums: List[int]) -> int:
        from heapq import nlargest
        return sum(nlargest(2, nums))-min(nums)
