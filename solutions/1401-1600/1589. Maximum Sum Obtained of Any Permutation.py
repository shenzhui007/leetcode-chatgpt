from itertools import accumulate
from typing import List

class Solution:
    def maxSumRangeQuery(self, nums: List[int], requests: List[List[int]]) -> int:
        deltas = [0] * (len(nums) + 1)
        for left, right in requests:
            deltas[left] += 1
            deltas[right + 1] -= 1
        visits = sorted(accumulate(deltas[:-1]))
        return sum(value * count for value, count in zip(sorted(nums), visits)) % (10**9 + 7)
