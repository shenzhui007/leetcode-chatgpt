from typing import List


class Solution:
    def minDistinctFreqPair(self, nums: List[int]) -> List[int]:
        from collections import Counter
        f = Counter(nums)
        x = min(f)
        y = min((v for v in f if f[v] != f[x]), default=None)
        return [x, y] if y is not None else [-1, -1]
