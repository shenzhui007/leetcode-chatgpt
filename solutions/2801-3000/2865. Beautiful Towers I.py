from typing import List


class Solution:
    def maximumSumOfHeights(self, heights: List[int]) -> int:
        best = 0
        for peak, height in enumerate(heights):
            total = bound = height
            for i in range(peak - 1, -1, -1):
                bound = min(bound, heights[i])
                total += bound
            bound = height
            for i in range(peak + 1, len(heights)):
                bound = min(bound, heights[i])
                total += bound
            best = max(best, total)
        return best
