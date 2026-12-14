from typing import List


class Solution:
    def maximumSum(self, nums: List[int]) -> int:
        from itertools import combinations
        from heapq import nlargest
        a = []
        for r in range(3):
            a.extend(nlargest(3, (x for x in nums if x%3 == r)))
        return max((sum(t) for t in combinations(a, 3) if sum(t)%3 == 0), default=0)
