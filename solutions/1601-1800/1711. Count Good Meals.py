from collections import defaultdict
from typing import List

class Solution:
    def countPairs(self, deliciousness: List[int]) -> int:
        counts = defaultdict(int)
        powers = [1 << bit for bit in range((2 * max(deliciousness)).bit_length())]
        total = 0
        for value in deliciousness:
            total += sum(counts.get(power - value, 0) for power in powers)
            counts[value] += 1
        return total % (10**9 + 7)
