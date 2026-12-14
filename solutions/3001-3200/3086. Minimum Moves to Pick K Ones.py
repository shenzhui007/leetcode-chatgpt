from itertools import accumulate
from typing import List


class Solution:
    def minimumMoves(self, nums: List[int], k: int, maxChanges: int) -> int:
        positions = [i for i, x in enumerate(nums) if x]
        if not positions:
            return 2 * k
        prefix = list(accumulate(positions, initial=0))
        least = max(1, k - maxChanges)
        # Only the starting cell and its two neighbors cost less than a change.
        most = min(k, len(positions), max(3, least))
        best = float("inf")
        for size in range(least, most + 1):
            half = size // 2
            for left in range(len(positions) - size + 1):
                right = left + size
                # Sum distances to a median by pairing the two halves.
                upper = prefix[right] - prefix[right - half]
                lower = prefix[left + half] - prefix[left]
                best = min(best, upper - lower + 2 * (k - size))
        return best
