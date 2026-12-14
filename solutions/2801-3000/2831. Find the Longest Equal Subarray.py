from collections import defaultdict
from typing import List


class Solution:
    def longestEqualSubarray(self, nums: List[int], k: int) -> int:
        positions = defaultdict(list)
        for i, value in enumerate(nums):
            positions[value].append(i)

        best = 0
        for indices in positions.values():
            left = 0
            for right, i in enumerate(indices):
                # Remove the nonmatching elements between these occurrences.
                while i - indices[left] - (right - left) > k:
                    left += 1
                best = max(best, right - left + 1)
        return best
