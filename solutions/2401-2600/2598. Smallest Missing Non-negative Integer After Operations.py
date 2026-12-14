from collections import Counter
from typing import List


class Solution:
    def findSmallestInteger(self, nums: List[int], value: int) -> int:
        counts = Counter(x % value for x in nums)
        mex = 0
        while counts[mex % value]:
            counts[mex % value] -= 1
            mex += 1
        return mex
