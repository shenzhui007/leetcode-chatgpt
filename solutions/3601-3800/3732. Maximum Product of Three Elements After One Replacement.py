from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        from heapq import nlargest
        a, b = nlargest(2, map(abs, nums))
        return a*b*100000
