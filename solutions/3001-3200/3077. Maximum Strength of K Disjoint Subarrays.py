from math import inf
from typing import List


class Solution:
    def maximumStrength(self, nums: List[int], k: int) -> int:
        best = [0] + [-inf] * k
        ending = [-inf] * (k + 1)
        for i, x in enumerate(nums, 1):
            for j in range(min(i, k), 0, -1):
                weight = k - j + 1
                if j % 2 == 0:
                    weight = -weight
                # Extend the current segment or start it after j - 1 completed segments.
                ending[j] = max(ending[j], best[j - 1]) + weight * x
                best[j] = max(best[j], ending[j])
        return best[k]
