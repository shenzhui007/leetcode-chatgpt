from typing import List

class Solution:
    def maxArea(self, h: int, w: int, horizontalCuts: List[int], verticalCuts: List[int]) -> int:
        def largest_gap(size, cuts):
            positions = [0] + sorted(cuts) + [size]
            return max(positions[i] - positions[i - 1] for i in range(1, len(positions)))
        return largest_gap(h, horizontalCuts) * largest_gap(w, verticalCuts) % (10**9 + 7)
