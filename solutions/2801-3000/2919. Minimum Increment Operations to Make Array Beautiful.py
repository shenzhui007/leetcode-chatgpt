from typing import List


class Solution:
    def minIncrementOperations(self, nums: List[int], k: int) -> int:
        a = b = c = 0
        for x in nums:
            # Consecutive chosen positions may be at most three places apart.
            a, b, c = b, c, min(a, b, c) + max(0, k - x)
        return min(a, b, c)
