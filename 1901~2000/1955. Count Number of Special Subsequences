from typing import List

class Solution:
    def countSpecialSubsequences(self, nums: List[int]) -> int:
        mod = 10**9 + 7
        counts = [0,0,0]
        for value in nums:
            count = 1 if value == 0 else counts[value-1]
            counts[value] = (2*counts[value]+count) % mod
        return counts[2]
