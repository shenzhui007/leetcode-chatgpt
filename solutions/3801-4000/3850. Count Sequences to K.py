from typing import List


class Solution:
    def countSequences(self, nums: List[int], k: int) -> int:
        from collections import Counter
        from fractions import Fraction
        dp = {Fraction(1): 1}
        for x in nums:
            nxt = Counter()
            for v, count in dp.items():
                nxt[v] += count
                nxt[v*x] += count
                nxt[v/x] += count
            dp = nxt
        return dp.get(k, 0)
