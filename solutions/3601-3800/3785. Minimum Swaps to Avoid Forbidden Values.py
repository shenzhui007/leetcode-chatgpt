from typing import List


class Solution:
    def minSwaps(self, nums: List[int], forbidden: List[int]) -> int:
        from collections import Counter
        if max((Counter(nums)+Counter(forbidden)).values()) > len(nums):
            return -1
        bad = Counter(x for x, y in zip(nums, forbidden) if x == y)
        return max((sum(bad.values())+1)//2, max(bad.values(), default=0))
