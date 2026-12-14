from typing import List


class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        from collections import Counter
        return sum(x*f for x, f in Counter(nums).items() if f%k == 0)
