from collections import defaultdict
from typing import List

class Solution:
    def countTriplets(self, arr: List[int]) -> int:
        counts = defaultdict(int, {0: 1})
        positions = defaultdict(int)
        prefix = total = 0
        for end, value in enumerate(arr):
            prefix ^= value
            total += counts[prefix] * end - positions[prefix]
            counts[prefix] += 1
            positions[prefix] += end + 1
        return total
