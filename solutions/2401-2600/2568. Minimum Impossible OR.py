from typing import List


class Solution:
    def minImpossibleOR(self, nums: List[int]) -> int:
        present = 0
        for x in nums:
            if x & (x - 1) == 0:
                present |= x
        # Every smaller number is a union of available single-bit values.
        return (present + 1) & ~present
