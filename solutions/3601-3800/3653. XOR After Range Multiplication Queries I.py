from typing import List


class Solution:
    def xorAfterQueries(self, nums: List[int], queries: List[List[int]]) -> int:
        from functools import reduce
        from operator import xor
        a = nums.copy()
        for l, r, k, v in queries:
            for i in range(l, r+1, k):
                a[i] = a[i]*v%1000000007
        return reduce(xor, a)
