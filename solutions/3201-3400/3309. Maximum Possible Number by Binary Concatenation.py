from typing import List


class Solution:
    def maxGoodNumber(self, nums: List[int]) -> int:
        from itertools import permutations
        return max(int("".join(p), 2) for p in permutations(format(x, "b") for x in nums))
