from collections import Counter
from typing import List

class Solution:
    def countExcellentPairs(self, nums: List[int], k: int) -> int:
        counts = Counter(value.bit_count() for value in set(nums))
        return sum(a_count * b_count for a, a_count in counts.items()
                   for b, b_count in counts.items() if a + b >= k)
