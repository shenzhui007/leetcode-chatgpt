from collections import Counter
from typing import List


class Solution:
    def maximumLength(self, nums: List[int]) -> int:
        counts = Counter(nums)
        ones = counts[1]
        best = ones if ones % 2 else ones - 1
        for x in counts:
            if x == 1:
                continue
            length = 1
            while counts[x] >= 2 and x * x in counts:
                length += 2
                x *= x
            best = max(best, length)
        return best
