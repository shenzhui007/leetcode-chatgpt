from typing import List


class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        from collections import Counter
        from bisect import bisect_left
        n = len(nums)
        ranks = [nums]
        w = 1
        while 2*w <= n:
            prev = ranks[-1]
            ids = {}
            ranks.append([ids.setdefault(pair, len(ids)) for pair in zip(prev, prev[w:])])
            w *= 2

        def unique(size):
            j = size.bit_length()-1
            a = ranks[j]
            return 1 in Counter(zip(a, a[size-(1 << j):])).values()

        return 1+bisect_left(range(1, n+1), True, key=unique)
