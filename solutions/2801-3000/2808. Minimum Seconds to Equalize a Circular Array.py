from collections import defaultdict
from typing import List


class Solution:
    def minimumSeconds(self, nums: List[int]) -> int:
        positions = defaultdict(list)
        for i, value in enumerate(nums):
            positions[value].append(i)

        n = len(nums)
        best = n
        for indices in positions.values():
            gap = n + indices[0] - indices[-1]
            for i in range(1, len(indices)):
                gap = max(gap, indices[i] - indices[i - 1])
            best = min(best, gap // 2)
        return best
