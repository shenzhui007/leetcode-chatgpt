from typing import List


class Solution:
    def firstUniqueFreq(self, nums: List[int]) -> int:
        from collections import Counter
        freq = Counter(nums)
        count = Counter(freq.values())
        return next((x for x in nums if count[freq[x]] == 1), -1)
