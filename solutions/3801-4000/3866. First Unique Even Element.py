from typing import List


class Solution:
    def firstUniqueEven(self, nums: List[int]) -> int:
        from collections import Counter
        freq = Counter(nums)
        return next((x for x in nums if x%2 == 0 and freq[x] == 1), -1)
