from typing import List


class Solution:
    def minBitwiseArray(self, nums: List[int]) -> List[int]:
        return [x - (((x + 1) & -(x + 1)) >> 1) if x & 1 else -1 for x in nums]
