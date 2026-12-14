from bisect import bisect_left
from itertools import accumulate
from typing import List


class Solution:
    def minOperations(self, nums: List[int], queries: List[int]) -> List[int]:
        values = sorted(nums)
        prefix = list(accumulate(values, initial=0))
        result = []
        for x in queries:
            i = bisect_left(values, x)
            increase = x * i - prefix[i]
            decrease = prefix[-1] - prefix[i] - x * (len(values) - i)
            result.append(increase + decrease)
        return result
