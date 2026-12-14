from typing import List


class Solution:
    def countSpecialIntegers(self, nums: List[int]) -> int:
        from collections import Counter
        from itertools import groupby
        runs = Counter(x for x, _ in groupby(nums))
        return sum(c == 1 for c in runs.values())
