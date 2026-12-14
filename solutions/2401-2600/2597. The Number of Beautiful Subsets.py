from collections import Counter
from typing import List


class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        counts = Counter(nums)
        total = 1
        for start in counts:
            if start - k in counts:
                continue
            # Only neighboring values in the same step-k chain conflict.
            skip, take = 1, 0
            x = start
            while x in counts:
                choices = (1 << counts[x]) - 1
                skip, take = skip + take, skip * choices
                x += k
            total *= skip + take
        return total - 1
