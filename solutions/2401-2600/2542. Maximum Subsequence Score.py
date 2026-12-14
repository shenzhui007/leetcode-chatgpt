from heapq import heappop, heappush
from typing import List


class Solution:
    def maxScore(self, nums1: List[int], nums2: List[int], k: int) -> int:
        chosen = []
        total = best = 0
        for minimum, value in sorted(zip(nums2, nums1), reverse=True):
            # The current item supplies the minimum. Keep the best k-1 earlier values.
            heappush(chosen, value)
            total += value
            if len(chosen) == k:
                best = max(best, total * minimum)
                total -= heappop(chosen)
        return best
