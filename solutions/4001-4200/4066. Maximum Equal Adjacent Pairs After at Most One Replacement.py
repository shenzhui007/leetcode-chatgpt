from typing import List


class Solution:
    def maxEqualAdjacentPairs(self, nums: List[int]) -> int:
        from collections import Counter
        edges = Counter()
        equal = 0
        for a, b in zip(nums, nums[1:]):
            if a == b:
                equal += 1
            else:
                edges[min(a, b), max(a, b)] += 1
        return equal + max(edges.values(), default=0)
