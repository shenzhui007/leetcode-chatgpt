from typing import List


class Solution:
    def maximumOr(self, nums: List[int], k: int) -> int:
        seen = repeated = 0
        for x in nums:
            repeated |= seen & x
            seen |= x
        # Removing x clears only the bits that occur in x alone.
        return max((seen ^ x) | repeated | (x << k) for x in nums)
