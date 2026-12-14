from collections import Counter
from typing import List


class Solution:
    def minGroupsForValidAssignment(self, balls: List[int]) -> int:
        counts = Counter(balls).values()
        for size in range(min(counts), 0, -1):
            total = 0
            for count in counts:
                groups = (count + size) // (size + 1)
                if groups * size > count:
                    break
                total += groups
            else:
                return total
